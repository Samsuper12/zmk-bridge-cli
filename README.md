# ZMK Bridge CLI

A CLI for the [Bridge](https://github.com/Samsuper12/bridge-zmk-module) module that enables dynamic keyboard 
configuration and extended features through USB connection.

---

### How to use
Use is straightforward and as simple as possible. All commands (except `config`) generate automatically, depending on what 
Bridge modules are installed in your ZMK keyboard. In the example below, a module is used `os`
from [OS-Layer](https://github.com/Samsuper12/os-layer-zmk-module) 


Detect: 
```commandline
zmk-bridge config --list
```
Connect:
```commandline
zmk-bridge config --device /dev/tty.usbmodem833101
```

Use:
```commandline
zmk-bridge os --cmd "set_current_os: 1"
```
---
### Installation

Install required Python libs:
```commandline
pip install pyserial protobuf
```

Add exec rights (Unix)
```commandline
sudo chmod +x zmk-bridge
```
---


