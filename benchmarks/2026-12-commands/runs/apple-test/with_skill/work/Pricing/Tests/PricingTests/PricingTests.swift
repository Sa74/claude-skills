import Testing
@testable import Pricing

@Suite("Pricer")
struct PricingTests {
    private let pricer = Pricer(unitCents: 250)

    // MARK: - Discount tiers

    @Test(
        "Discount tier for a quantity",
        arguments: [
            (1, 0), (9, 0),
            (10, 10), (11, 10), (99, 10),
            (101, 20), (150, 20), (10_000, 20),
        ]
    )
    func discountTier(quantity: Int, expectedPercent: Int) {
        #expect(pricer.discountPercent(for: quantity) == expectedPercent)
    }

    @Test("Exactly 100 items gets the 20% tier, as documented")
    func discountAtOneHundred() {
        withKnownIssue("Pricer uses `quantity > 100`; the doc comment says 20% for 100 or more") {
            #expect(pricer.discountPercent(for: 100) == 20)
        }
    }

    // MARK: - Totals

    @Test(
        "Total after discount, in cents",
        arguments: [
            (1, 250),
            (3, 750),
            (9, 2_250),
            (10, 2_250),     // 2_500 - 10%
            (99, 22_275),    // 24_750 - 10%
            (101, 20_200),   // 25_250 - 20%
            (150, 30_000),   // 37_500 - 20%
        ]
    )
    func total(quantity: Int, expectedCents: Int) throws {
        #expect(try pricer.total(quantity: quantity) == expectedCents)
    }

    @Test("A quantity of 10 costs no more than a quantity of 9")
    func discountNeverRaisesPriceAtFirstTier() throws {
        #expect(try pricer.total(quantity: 10) <= pricer.total(quantity: 9))
    }

    @Test("A free item totals zero at every tier", arguments: [1, 10, 101])
    func freeItem(quantity: Int) throws {
        #expect(try Pricer(unitCents: 0).total(quantity: quantity) == 0)
    }

    @Test("Total is rounded down to the cent, as documented")
    func totalRoundsDown() throws {
        // 15 items at 1 cent: 15 - 10% = 13.5 cents, documented as rounding down to 13.
        let total = try Pricer(unitCents: 1).total(quantity: 15)
        withKnownIssue("Integer division truncates the discount, so the total rounds up (14)") {
            #expect(total == 13)
        }
    }

    // MARK: - Invalid input

    @Test("Zero or negative quantity throws invalidQuantity", arguments: [0, -1, Int.min])
    func invalidQuantity(quantity: Int) {
        #expect(throws: PricingError.invalidQuantity) {
            try pricer.total(quantity: quantity)
        }
    }

    @Test("A quantity whose gross overflows Int traps instead of throwing")
    func grossOverflowTraps() async {
        // Documents current behaviour: `unitCents * quantity` overflows and crashes the process.
        await #expect(processExitsWith: .failure) {
            _ = try Pricer(unitCents: 250).total(quantity: Int.max / 100)
        }
    }
}
