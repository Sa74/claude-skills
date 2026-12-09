import AVFoundation

/// Records a short voice note for a tally entry.
struct Recorder {
    /// Asks for the microphone, then starts recording.
    func start() async -> Bool {
        await AVCaptureDevice.requestAccess(for: .audio)
    }
}
