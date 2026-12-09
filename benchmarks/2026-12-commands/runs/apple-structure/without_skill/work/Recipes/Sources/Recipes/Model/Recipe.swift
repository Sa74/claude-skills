import Foundation
import SwiftUI

/// A recipe the user saved.
struct Recipe: Identifiable, Codable, Sendable {
    let id: UUID
    var title: String
    var minutes: Int
    var colorHex: String

    /// The card colour shown in the list.
    var tint: Color { Color(hex: colorHex) }
}
