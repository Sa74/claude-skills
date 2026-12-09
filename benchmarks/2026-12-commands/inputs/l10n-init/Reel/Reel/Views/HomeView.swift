import SwiftUI

struct HomeView: View {
    private let heading = "Now showing"
    let runtime: Int

    var body: some View {
        NavigationStack {
            VStack(alignment: .leading) {
                Text(heading).font(.largeTitle)
                Text("\(runtime) minutes")
                Button("Add to Watchlist") {}
            }
            .navigationTitle("Trailers")
            .searchable(text: .constant(""), prompt: "Search movies")
        }
    }
}
