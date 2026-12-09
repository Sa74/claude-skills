import Testing
@testable import Pricing

@Suite("Pricer")
struct PricingTests {
    private let pricer = Pricer(unitCents: 250)

    // MARK: - Converted from XCTest

    @Test("No discount below ten items")
    func noDiscountBelowTen() throws {
        #expect(try pricer.total(quantity: 3) == 750)
    }

    @Test("Ten percent at exactly ten items")
    func tenPercentAtTen() throws {
        #expect(pricer.discountPercent(for: 10) == 10)
        #expect(try pricer.total(quantity: 10) == 2250)
    }

    @Test("Twenty percent for large orders")
    func twentyPercentForLargeOrders() {
        #expect(pricer.discountPercent(for: 150) == 20)
    }

    // MARK: - Discount tiers

    @Test(
        "Discount tier boundaries that match the documented contract",
        arguments: [
            (quantity: 1, percent: 0),
            (quantity: 9, percent: 0),
            (quantity: 10, percent: 10),
            (quantity: 11, percent: 10),
            (quantity: 99, percent: 10),
            (quantity: 101, percent: 20),
            (quantity: 10_000, percent: 20),
        ]
    )
    func discountTierBoundaries(quantity: Int, percent: Int) {
        #expect(pricer.discountPercent(for: quantity) == percent)
    }

    /// The doc comment says "20% for 100 or more", but the code uses `quantity > 100`,
    /// so an order of exactly 100 gets 10%. Pinned to the documented contract.
    @Test("Twenty percent at exactly one hundred items")
    func twentyPercentAtExactlyHundred() {
        withKnownIssue("discountPercent uses `> 100`; the doc says 100 or more") { () throws in
            #expect(pricer.discountPercent(for: 100) == 20)
            #expect(try pricer.total(quantity: 100) == 20_000)
        }
    }

    // MARK: - Totals

    @Test(
        "Totals across every tier",
        arguments: [
            (quantity: 1, total: 250),
            (quantity: 9, total: 2_250),
            (quantity: 99, total: 22_275),
            (quantity: 101, total: 20_200),
        ]
    )
    func totalsAcrossTiers(quantity: Int, total: Int) throws {
        #expect(try pricer.total(quantity: quantity) == total)
    }

    @Test("A free item totals zero at every tier", arguments: [1, 10, 150])
    func freeItemTotalsZero(quantity: Int) throws {
        #expect(try Pricer(unitCents: 0).total(quantity: quantity) == 0)
    }

    /// 15 items at 1 cent = 15 cents gross, 10% off = 13.5 cents exactly.
    /// "Rounded down to the cent" means 13. The code truncates the *discount*
    /// (1.5 -> 1), which rounds the *total* up to 14.
    @Test("Fractional totals round down to the cent")
    func fractionalTotalRoundsDown() {
        withKnownIssue("total truncates the discount, which rounds the total up") { () throws in
            #expect(try Pricer(unitCents: 1).total(quantity: 15) == 13)
        }
    }

    // MARK: - Invalid input

    @Test("Zero or negative quantity throws invalidQuantity", arguments: [0, -1, Int.min])
    func nonPositiveQuantityThrows(quantity: Int) {
        #expect(throws: PricingError.invalidQuantity) {
            try pricer.total(quantity: quantity)
        }
    }
}
