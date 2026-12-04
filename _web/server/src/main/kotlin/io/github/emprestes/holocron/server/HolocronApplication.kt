package io.github.emprestes.holocron.server

import org.springframework.boot.autoconfigure.SpringBootApplication
import org.springframework.boot.runApplication

@SpringBootApplication
class HolocronApplication

fun main(args: Array<String>) {
    runApplication<HolocronApplication>(*args)
}
