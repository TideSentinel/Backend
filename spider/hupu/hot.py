import requests
import re

def fetch_hupu_hot():
    # 1. 虎扑热榜页面 URL
    url = "https://bbs.hupu.com/topic-daily-hot"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    }

    try:
        # 2. 获取 HTML 内容
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        html_content = response.text

        # 3. 正则表达式匹配 (对应原代码的 regex)
        # Python 的 re.DOTALL 对应 TS 的 [\s\S]*?，允许 . 匹配换行符
        pattern = r'<li class="bbs-sl-web-post-body">.*?<a href="(/[^"]+?\.html)"[^>]*?class="p-title"[^>]*>([^<]+)</a>'
        
        # re.findall 直接返回所有匹配项，比 while 循环更简洁
        matches = re.findall(pattern, html_content, re.DOTALL)

        # 4. 格式化结果
        result = []
        for path, title in matches:
            full_url = f"https://bbs.hupu.com{path}"
            result.append({
                "id": path,
                "title": title.strip(),
                "url": full_url,
                "mobileUrl": full_url
            })
            
        return result

    except Exception as e:
        print(f"抓取虎扑热榜失败: {e}")
        return []
