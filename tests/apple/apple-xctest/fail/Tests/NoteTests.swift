import XCTest

final class NoteTests: XCTestCase {
    func testTitle() {
        XCTAssertEqual(" a ".trimmingCharacters(in: .whitespaces), "a")
    }
}
