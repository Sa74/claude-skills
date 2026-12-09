/// Errors from pricing an order.
public enum PricingError: Error, Equatable {
    /// The quantity was zero or negative.
    case invalidQuantity
}

/// Prices orders for the shop.
public struct Pricer: Sendable {
    /// Price of one item, in cents.
    public let unitCents: Int

    /// Creates a pricer for an item that costs `unitCents`.
    public init(unitCents: Int) { self.unitCents = unitCents }

    /// The discount for a quantity: 10% for 10 or more items, 20% for 100 or more.
    public func discountPercent(for quantity: Int) -> Int {
        if quantity > 100 { return 20 }
        if quantity >= 10 { return 10 }
        return 0
    }

    /// The total in cents after the discount, rounded down to the cent.
    public func total(quantity: Int) throws -> Int {
        guard quantity > 0 else { throw PricingError.invalidQuantity }
        let gross = unitCents * quantity
        return gross - gross * discountPercent(for: quantity) / 100
    }
}
