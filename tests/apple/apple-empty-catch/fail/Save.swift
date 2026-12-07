func save(_ write: () throws -> Void) {
    do {
        try write()
    } catch {}
}

func saveAgain(_ write: () throws -> Void) {
    do {
        try write()
    } catch {
    }
}
