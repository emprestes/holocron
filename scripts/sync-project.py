#!/usr/bin/env python3
"""Synchronize Holocron issues to an existing user-owned GitHub Project."""
import json
import os
import subprocess

REPO = "emprestes/holocron"
OWNER = "emprestes"
NUMBER = int(os.environ["PROJECT_NUMBER"])
STATUSES = ["Backlog", "Refinement", "Ready", "In Progress", "In Review", "Testing", "Done"]

def gh(*args):
    return json.loads(subprocess.check_output(["gh", *args], text=True))

def gql(query, **variables):
    payload = json.dumps({"query": query, "variables": variables})
    result = json.loads(subprocess.check_output(
        ["gh", "api", "graphql", "--input", "-"], input=payload, text=True))
    if result.get("errors"):
        raise RuntimeError(result["errors"])
    return result["data"]

project = gql("""query($owner:String!, $number:Int!) {
  user(login:$owner) { projectV2(number:$number) { id title fields(first:100) {
    nodes { ... on ProjectV2SingleSelectField { id name options { id name } } }
  } } }
}""", owner=OWNER, number=NUMBER)["user"]["projectV2"]
if project is None:
    raise RuntimeError("Project not found")
pid = project["id"]
fields = {f["name"]: f for f in project["fields"]["nodes"] if f and "name" in f}
status = fields["Status"]
options = {o["name"]: o["id"] for o in status["options"]}
missing = set(STATUSES) - options.keys()
if missing:
    raise RuntimeError(f"Configure missing Status options first: {sorted(missing)}")

items = {}
cursor = None
while True:
    page = gql("""query($id:ID!, $cursor:String) {
      node(id:$id) { ... on ProjectV2 { items(first:100, after:$cursor) {
        pageInfo { hasNextPage endCursor }
        nodes { id content { ... on Issue { id } }
          fieldValueByName(name:"Status") { ... on ProjectV2ItemFieldSingleSelectValue { name } }
        }
      } } }
    }""", id=pid, cursor=cursor)["node"]["items"]
    for item in page["nodes"]:
        if item.get("content") and item["content"].get("id"):
            items[item["content"]["id"]] = item
    if not page["pageInfo"]["hasNextPage"]:
        break
    cursor = page["pageInfo"]["endCursor"]

event = {}
if os.environ.get("GITHUB_EVENT_PATH"):
    with open(os.environ["GITHUB_EVENT_PATH"]) as f:
        event = json.load(f)
event_name = os.environ.get("GITHUB_EVENT_NAME")
if event_name == "issues":
    issue = event["issue"]
    issues = [{"id": issue["node_id"], "number": issue["number"],
               "state": issue["state"].upper(), "stateReason": issue.get("state_reason")}]
else:
    issues = gh("issue", "list", "--repo", REPO, "--state", "all",
                "--limit", "1000", "--json", "id,number,state,stateReason")

for issue in issues:
    reason = (issue.get("stateReason") or "").upper()
    if reason in {"DUPLICATE", "NOT_PLANNED"} or issue["number"] == 22:
        continue
    existing = items.get(issue["id"])
    if existing is None:
        if issue["state"] != "OPEN":
            continue
        item_id = gql("""mutation($p:ID!, $c:ID!) {
          addProjectV2ItemById(input:{projectId:$p,contentId:$c}) { item { id } }
        }""", p=pid, c=issue["id"])["addProjectV2ItemById"]["item"]["id"]
        target = "Backlog"
    else:
        item_id = existing["id"]
        current = (existing.get("fieldValueByName") or {}).get("name")
        if issue["state"] == "CLOSED" and reason == "COMPLETED":
            target = "Done"
        elif issue["state"] == "OPEN" and (current is None or current == "Done"):
            target = "Backlog"
        else:
            continue
    gql("""mutation($p:ID!, $i:ID!, $f:ID!, $o:String!) {
      updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,fieldId:$f,
        value:{singleSelectOptionId:$o}}) { projectV2Item { id } }
    }""", p=pid, i=item_id, f=status["id"], o=options[target])
    print(f"#{issue['number']}: {target}")
