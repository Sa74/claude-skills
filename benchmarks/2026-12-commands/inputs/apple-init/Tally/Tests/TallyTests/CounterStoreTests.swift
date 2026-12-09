import XCTest
@testable import Tally

final class CounterStoreTests: XCTestCase {
    func testIncrement() {
        let store = CounterStore()
        store.increment()
        XCTAssertEqual(store.count, 1)
    }
}
