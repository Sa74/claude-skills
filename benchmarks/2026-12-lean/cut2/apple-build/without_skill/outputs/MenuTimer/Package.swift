// swift-tools-version: 6.0
import PackageDescription

let package = Package(
    name: "MenuTimer",
    platforms: [.macOS(.v15)],
    products: [
        .library(name: "MenuTimer", targets: ["MenuTimer"])
    ],
    targets: [
        .target(name: "MenuTimer"),
        .testTarget(name: "MenuTimerTests", dependencies: ["MenuTimer"])
    ],
    swiftLanguageModes: [.v6]
)
