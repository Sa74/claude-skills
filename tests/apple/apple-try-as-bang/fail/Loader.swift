import Foundation

func load(_ url: URL) -> Data {
    let data = try! Data(contentsOf: url)
    let object = data as! NSData
    return object as Data
}
