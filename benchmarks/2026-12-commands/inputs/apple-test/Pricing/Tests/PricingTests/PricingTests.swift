import XCTest
@testable import Pricing

final class PricingTests: XCTestCase {
    var pricer: Pricer!

    override func setUp() {
        pricer = Pricer(unitCents: 250)
    }

    func testNoDiscountBelowTen() throws {
        XCTAssertEqual(try pricer.total(quantity: 3), 750)
    }

    func testTenPercentAtTen() throws {
        XCTAssertEqual(pricer.discountPercent(for: 10), 10)
        XCTAssertEqual(try pricer.total(quantity: 10), 2250)
    }

    func testTwentyPercentForLargeOrders() {
        XCTAssertEqual(pricer.discountPercent(for: 150), 20)
    }
}
