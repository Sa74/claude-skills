enum SyncError: Error { case offline }

func sync(isOnline: Bool) throws {
    guard isOnline else { throw SyncError.offline }
    // "not implemented" in a comment is not a placeholder call
}
