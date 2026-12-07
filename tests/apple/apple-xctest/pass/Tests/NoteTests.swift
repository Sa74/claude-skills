import Testing

@Test func titleIsTrimmed() {
    #expect(" a ".trimmingCharacters(in: .whitespaces) == "a")
}
