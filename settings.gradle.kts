pluginManagement {
    includeBuild("build-logic/modular-plugin")
    repositories {
        gradlePluginPortal()
        mavenCentral()
    }
    plugins {
        id("org.springframework.boot") version "4.0.10"
        id("io.spring.dependency-management") version "1.1.7"
        id("com.diffplug.spotless") version "7.0.2"
        kotlin("jvm") version "2.2.20"
        kotlin("plugin.spring") version "2.2.20"
    }
}

rootProject.name = "holocron"

include(
    "_common",
    "_core:model",
    "_web:server",
)
