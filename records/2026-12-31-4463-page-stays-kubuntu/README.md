# Settings page stays while Save or Test runs, on Kubuntu (put.gd-desktop #4463)

Kubuntu 26.04, Wayland, in two desktop containers of the Kubernetes lab. "Before" is nightly 26.1231.12790, "after" is nightly 26.1231.12823, both the published packages. Real clicks and keys, a made-up key and a made-up server inside the container. Addresses and the bucket name are covered in grey.

| Picture | What it shows |
| --- | --- |
| `kubuntu-save.png` | After a click on "Save to keychain" 12790 jumps up the page and 12823 stays at the button |
| `kubuntu-test-running.png` | The same while "Test upload and link" runs |
| `kubuntu-test-failed.png` | The same after a test that fails |
| `kubuntu-locked-keyring.png` | 12823 while the locked keyring asks for its password, and after the login is stored |

Also run, without a picture here: a test that passes, Test with an empty access key, and Space on Test twice. 12823 stays and runs the test again both times. 12790 jumps, and Space goes to another control.
