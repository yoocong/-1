import json
import requests

def 查天气(城市):
    url = f"https://wttr.in/{城市}?format=j1"
    resp = requests.get(url)
    if resp.status_code != 200:
        raise RuntimeError(f"请求失败，状态码{resp.status_code}")
    return resp.json()

def 保存记录(记录,文件名="weather_history.json"):
    历史 = []
    try:
        with open(文件名,"r",encoding="utf-8") as f:
            历史 = json.load(f)
    except FileNotFoundError:
        pass
    历史.append(记录)
    with open(文件名,"w",encoding="utf-8") as f:
        json.dump(历史,f,ensure_ascii=False,indent=2)

def main():
    while True:
        城市 = input("输入城市名（输入q退出）：")
        if 城市 == "q":
            break
        try:
            数据 = 查天气(城市)
            当前 = 数据["current_condition"][0]
            记录 = {"城市":城市,"温度":当前["temp_C"],"天气":当前["weatherDesc"][0]["value"]}
            print(f"{城市}:{记录['温度']}℃，{记录['天气']}")
            保存记录(记录)
        except Exception as e:
            print("出错了：",e)
if __name__ == "__main__":
    main()
