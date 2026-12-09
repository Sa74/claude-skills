import SwiftUI

struct RootView: View {
    var body: some View {
        TabView {
            Color.clear
                .tabItem {
                    Label("Home", systemImage: "house")
                }
        }
    }
}
