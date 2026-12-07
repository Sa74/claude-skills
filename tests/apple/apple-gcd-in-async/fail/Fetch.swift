import Foundation

func refresh(_ update: @escaping () -> Void) async {
    let data = Data()
    DispatchQueue.main.async {
        _ = data
        update()
    }
}
