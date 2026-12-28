# Copy text: a letter-against-digit rule that turned right letters into digits (#4094)

A stopped try, not a released build. A change that gave a misread letter or digit back its other reading, when most
copies with nearly the same pixels had it, was run over 36 pictures of a Konsole window with made-up text on a Kubuntu
container desktop. The change was never merged.

- `copied-text-spoiled.png`: on the left the screen, Nimbus Mono PS 11, black on white, at 100% scale. On the right the
  text the change gave, drawn in another font. Red: a right `l` turned into `1`. Orange: still wrong, as the engine read
  it. Green: fixed. On this page 36 right letters were spoiled.

Based on nightly 90f4878ba. The engine words came from the text recognition of nightly 086c1470b, whose recognition code
is the same.
