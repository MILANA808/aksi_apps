# Improvement Guidelines (October 2025)

The skeleton AKSI apps should evolve to use the latest iOS 26 features and best practices. Here are guidelines, based on open public sources (2024‑2025), to guide further development:

## Architecture

- Use SwiftUI’s native data flow features. The `Observable` macro and the new `ObservableModel` protocols introduced in iOS 26 reduce boilerplate and replace MVVM patterns with more declarative state management.
- Prefer composition over inheritance. Break the UI into reusable components and keep business logic in view models.
- Choose the right persistence layer: `SwiftData` provides a lightweight Swift‑first database with built‑in CloudKit syncing for simple use cases, but `CoreData` remains better for complex relationships or large data sets【518036772902544†L62-L126】.

## AI and Machine Learning

- Integrate Apple’s new `FoundationModels` framework to run on‑device language models. Create a `LanguageModelSession` and call `respond()` or `streamResponse()` for generative tasks; use the `@Generable` and `@Guide` macros to obtain structured JSON for domain objects【658963913544540†L34-L71】【658963913544540†L126-L161】.
- For vision tasks, use ARKit’s improved object and room tracking (via `ObjectTrackingProvider` and `RoomTrackingProvider`) to anchor virtual objects in DressUpAR and related apps【877015665819730†L407-L413】. Use `Instant AR Placement` for quick object placement with LiDAR【877015665819730†L378-L398】.
- Utilize `SpeechAnalyzer` for transcription and voice activity detection. The modular API allows you to attach `SpeechTranscriber` and `SpeechDetector` modules for real‑time speech analysis; this API is 2.2× faster than Whisper on long audio【193292923057691†L230-L247】【193292923057691†L254-L339】.
- For health-related apps, keep an eye on new HealthKit capabilities and Apple Watch sensors, such as the hypertension notification algorithms introduced with Apple Watch Series 11【498723245285481†L190-L240】.

## Design

- Follow Apple’s 2025 design language (Liquid Glass). Use SwiftUI’s new `tabBarMinimizeBehavior()` and `tabViewBottomAccessory()` to create dynamic tab bars that shrink when content scrolls【636845561600403†L48-L83】.
- Use Apple’s new Icon Composer to generate simple, text‑free icons with minimal color accents【636845561600403†L70-L83】.
- Provide responsive layouts for iPhone, iPad, and Mac (via Mac Catalyst) and consider using visionOS for AR/VR projects.

## Accessibility and Privacy

- Ensure all AR and AI features degrade gracefully on devices without LiDAR or Pro hardware.
- Perform as much processing as possible on‑device and avoid sending personal data to servers. For apps handling health data (LifeScan, TeleHelp), comply with GDPR and provide clear consent flows.

## Testing and Deployment

- Use TestFlight for beta distribution. Each app should include unit tests and UI tests; apply continuous integration via GitHub Actions or Xcode Cloud.
- Prepare marketing assets (screenshots, descriptions) and localization.

These guidelines should help refine the current skeletons into production‑ready apps.
