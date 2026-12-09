import Observation

/// Counts things for the menu bar.
@Observable
final class CounterStore {
    private(set) var count = 0

    /// Adds one to the count.
    func increment() { count += 1 }
}
