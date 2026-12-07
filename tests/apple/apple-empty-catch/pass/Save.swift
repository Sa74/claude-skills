import os

func save(_ write: () throws -> Void) {
    do {
        try write()
    } catch {
        Logger().error("save failed: \(error.localizedDescription)")
    }
}
