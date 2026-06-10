import winreg

def check_dark_mode():
    registry_path = r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize"
    value_name = "AppsUseLightTheme"
    
    try:
        
       	with winreg.OpenKey(winreg.HKEY_CURRENT_USER, registry_path) as key:
            value, reg_type = winreg.QueryValueEx(key, value_name)    
            if value == 0:
                print("Dark Mode is ENABLED!")
            else:
                print("Dark Mode is DISABLED (Light Mode is active)! ☀️")
                
    except FileNotFoundError:
        print("مسیر رجیستری پیدا نشد! احتمالاً نسخه ویندوز شما قدیمی است.")
    except Exception as e:
        print(f"خطایی رخ داد: {e}")
check_dark_mode()

input("press enter to close")