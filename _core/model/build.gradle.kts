plugins {
    id("kotlin")
}

dependencies {
    api(project(":_common"))
    testImplementation(kotlin("test"))
}
