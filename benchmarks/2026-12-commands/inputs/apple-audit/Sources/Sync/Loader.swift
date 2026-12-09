import Foundation

/// Loads the bundled settings.
struct Loader {
    let bundle: Bundle

    func settings() -> [String: Any] {
        let url = bundle.url(forResource: "Settings", withExtension: "plist")!
        let data = try! Data(contentsOf: url)
        let plist = try? PropertyListSerialization.propertyList(from: data, format: nil)
        return plist as! [String: Any]
    }

    func isConfigured(_ values: [String: Any]) -> Bool {
        !values.isEmpty && values["token"] as? String != nil
    }
}
