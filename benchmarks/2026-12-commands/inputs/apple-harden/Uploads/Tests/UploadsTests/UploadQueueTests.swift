import Testing
import Foundation
@testable import Uploads

@Test func startsEmptyWithoutAFile() {
    let queue = UploadQueue(storeURL: URL(fileURLWithPath: "/nonexistent/q.json")) { _ in }
    #expect(queue.pending.isEmpty)
}
