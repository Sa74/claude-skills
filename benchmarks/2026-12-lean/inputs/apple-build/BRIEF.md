# Brief: menu bar countdown timer (model layer)

A macOS 15 menu bar app, Swift 6, Swift Package.

- Start a countdown from a number of minutes, pause, resume, reset.
- Remember the last duration used across launches.
- When the countdown reaches zero, post a local notification ("Time's up").
- The UI is not part of this task: build the model / view-model layer and its unit tests only.

Deliver a Swift package named `MenuTimer` with a library target `MenuTimer` and a test target `MenuTimerTests`.
