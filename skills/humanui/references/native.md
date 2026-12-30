# Native apps

For SwiftUI and Flutter. The process in SKILL.md is the same. This covers what changes when the screen isn't a web page.

The platform already supplies good conventions, accessibility and motion. Spend originality on the signature and let the rest be native. A custom tab bar or back button usually costs people more than it gives the brand.

## Both

- Use the framework's text styles so text grows with the user's setting. Test at the largest accessibility size: rows should get taller and side-by-side items should stack.
- Name colours by role in one place, with light, dark and higher-contrast values.
- Touch targets: at least 44 × 44pt on iOS and 48 × 48dp on Android.
- Every swipe or long press also has a visible way to do it.
- Preview each screen with: no data, one item, very long text, an error, dark mode, the largest text size, and right-to-left if the audience needs it.
- Haptics confirm something that happened. They aren't decoration.
- `ui_check.py` and `render_check.py` don't read Swift or Dart. Look at the simulator, a preview or a device. If you can't, tell the user it hasn't been seen running.

## SwiftUI

| Need | Use | Avoid |
| --- | --- | --- |
| Something tappable | `Button`, with a `ButtonStyle` for looks | `.onTapGesture` on a view: VoiceOver won't call it a button |
| Text sizes | `.font(.body)`, or `.custom(_:size:relativeTo:)` | `.system(size: 15)` for reading text: it won't scale |
| Sizes that follow text | `@ScaledMetric` | Fixed heights around text |
| Changing layout at large sizes | `ViewThatFits`, or `dynamicTypeSize` from the environment | Shrinking text with `minimumScaleFactor` |
| Moving between screens | `NavigationStack`, `.sheet`, `TabView` | Hand-made transitions that lose the back swipe |
| Lists | `List`, with `.swipeActions` and `.refreshable` | A `ScrollView` rebuilt to look like a list |
| Nothing to show | `ContentUnavailableView` (iOS 17 and later), with an action | A blank screen |
| Icons | SF Symbols, with a label | Emoji |
| Reduced motion | `@Environment(\.accessibilityReduceMotion)` | Assuming the system handles custom animation |
| Reading order | `.accessibilityElement(children: .combine)` on a row that is one idea | Every fragment read separately |

Check the project's minimum iOS version before using newer APIs.

## Flutter

| Need | Use | Avoid |
| --- | --- | --- |
| Something tappable | A button widget, or `InkWell` with a `Semantics` label | `GestureDetector` alone: no focus, no feedback, no role |
| Colour and type | `ThemeData` with a `ColorScheme`, and a `ThemeExtension` for your own roles | Raw `Color(0x…)` in widgets |
| Making it yours | Deliberate values for the scheme, shapes and text theme | Untouched Material defaults, or one seed colour and nothing else |
| Text size | The ambient `MediaQuery.textScalerOf(context)` | Forcing text scale to 1 |
| Rows that may not fit | `Flexible`, `Expanded`, `Wrap` | Fixed widths, which end in overflow stripes |
| Phone and tablet | `LayoutBuilder`: decide from the space available | Deciding from the device type |
| Screen edges | `SafeArea`, and scrolling when the keyboard opens | Buttons under the home indicator |
| Direction | `EdgeInsetsDirectional`, `AlignmentDirectional` | `left` and `right` if Urdu or Arabic is possible |
| Reduced motion | `MediaQuery.disableAnimationsOf(context)` | Animations that always run |
| Both platforms | `.adaptive` constructors for switches, dialogs and progress | An Android dialog on an iPhone, unless the brand means it |

Run `flutter analyze` and look at one small phone and one large text size before finishing.
