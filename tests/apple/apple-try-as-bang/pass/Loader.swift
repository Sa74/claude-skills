import Foundation

func load(_ url: URL) throws -> Data {
    let data = try Data(contentsOf: url)
    guard let text = String(data: data, encoding: .utf8) as String? else { return data }
    _ = text
    return data
}
