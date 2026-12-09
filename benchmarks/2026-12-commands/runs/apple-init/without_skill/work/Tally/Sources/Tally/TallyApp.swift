import SwiftUI

@main
struct TallyApp: App {
    @State private var store = CounterStore()

    var body: some Scene {
        MenuBarExtra("Tally", systemImage: "number") {
            Text("\(store.count)")
            Button("Add one") { store.increment() }
        }
    }
}
