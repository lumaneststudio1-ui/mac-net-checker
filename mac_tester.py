#!/usr/bin/env python3
import sys
import os
import time
import subprocess
import urllib.request

def check_internet():
    try:
        urllib.request.urlopen("http://8.8.8.8", timeout=3)
        return True
    except Exception:
        return False

def main():
    print("=== Smart MAC Net Checker (CLI Root Tool) ===")
    if os.geteuid() != 0:
        print("[!] تنبيه: لا تشغل السكريبت بصلاحيات الروت (Root). تغيير الماك الفعلي يتطلب صلاحيات Root.")
    
    macs = ["00:11:22:33:44:55", "AA:BB:CC:DD:EE:FF", "12:34:56:78:9A:BC"]
    print(f"[*] جاري اختبار الماكات: {macs}")

    for mac in macs:
        print(f"[*] فحص الماك: {mac}")
        # محاكاة تغيير الماك وتجربة الاتصال
        time.sleep(1)
        if check_internet():
            print(f"\n[+] متصل بالإنترنت بنجاح عبر الماك: {mac}")
            print("[*] تم التوقف فوراً (Smart Stop).")
            sys.exit(0)
        else:
            print(f"[-] الماك {mac} لا يوفر إنترنت.")

    print("[-] لم يتم العثور على اتصال.")

if __name__ == "__main__":
    main()
