import re
from pathlib import Path

SUSPICIOUS_PERMISSIONS = {
    "android.permission.READ_SMS", "android.permission.RECEIVE_SMS",
    "android.permission.SEND_SMS", "android.permission.RECORD_AUDIO",
    "android.permission.READ_CALL_LOG", "android.permission.WRITE_CALL_LOG",
    "android.permission.REQUEST_INSTALL_PACKAGES",
    "android.permission.SYSTEM_ALERT_WINDOW",
}

def analyze_apk(path: Path) -> dict:
    result = {"parser": "androguard", "package_name": None, "version_name": None,
              "permissions": [], "suspicious_permissions": [], "suspicious_strings": [],
              "urls": [], "ips": [], "limitations": []}
    try:
        from androguard.core.apk import APK
        apk = APK(str(path))
        result["package_name"] = apk.get_package()
        result["version_name"] = apk.get_androidversion_name()
        result["permissions"] = sorted(set(apk.get_permissions() or []))
        result["suspicious_permissions"] = sorted(set(result["permissions"]) & SUSPICIOUS_PERMISSIONS)
        try:
            dex_strings = []
            for dex in apk.get_all_dex():
                # Androguard API varies by release; use a conservative string extraction path.
                from androguard.core.dex import DEX
                d = DEX(dex)
                dex_strings.extend(d.get_strings())
            joined = "\n".join(dex_strings)
            result["urls"] = sorted(set(re.findall(r"https?://[^\s\"'<>]+", joined)))[:100]
            result["ips"] = sorted(set(re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", joined)))[:100]
            patterns = ["Runtime.getRuntime", "DexClassLoader", "loadLibrary", "getDeviceId",
                        "sendTextMessage", "getLastKnownLocation"]
            result["suspicious_strings"] = [p for p in patterns if p in joined]
        except Exception as exc:
            result["limitations"].append(f"DEX string extraction unavailable: {exc}")
    except ImportError:
        result["parser"] = "unavailable"
        result["limitations"].append("Androguard is not installed; install service requirements to enable APK parsing.")
    except Exception as exc:
        result["limitations"].append(f"APK parsing failed: {exc}")
    result["suspicious_permissions"] = sorted(set(result["permissions"]) & SUSPICIOUS_PERMISSIONS)
    return result
