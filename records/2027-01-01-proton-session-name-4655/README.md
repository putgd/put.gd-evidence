# The Proton session name in Settings, before and after

For put.gd-desktop #4654 and #4655. Synthetic widget pictures from the app's own settings test, drawn without a desktop
(Qt offscreen) in a lab container with Ubuntu 26.04. The destinations and the login are made up, and nothing reached
Proton. They show the words and the layout, not desktop behavior.

- `before-*.png`: put.gd at bf54d5d34f574df079105d7f875a0a26d91d892d
- `after-*.png`: put.gd at faa30c762791eab9919707c88e1f61e34d444a73
- `*-question.png`: the question before a Proton Drive destination is removed
- `*-message.png`: Settings after the removal, when Proton didn't confirm the sign-out. The message is at the bottom.

Each build had one extra local change to the test, which saves the pictures and then stops it.
