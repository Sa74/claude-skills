// swift-tools-version:5.10
import PackageDescription

let package = Package(
    name: "Uploads",
    platforms: [.macOS(.v14)],
    targets: [
        .target(
            name: "Uploads",
            swiftSettings: [.enableExperimentalFeature("StrictConcurrency")]
        ),
        .testTarget(
            name: "UploadsTests",
            dependencies: ["Uploads"],
            swiftSettings: [.enableExperimentalFeature("StrictConcurrency")]
        ),
    ]
)
