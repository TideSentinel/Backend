import requests
import re
import json

def fetch_ifeng_hot():
    """
    抓取凤凰网热要闻数据
    """
    url = "https://www.ifeng.com/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    }

    try:
        # 1. 请求首页源码
        response = requests.get(url, headers=headers, timeout=10)
        response.encoding = 'utf-8' # 确保中文解析正确
        html_content = response.text

        # 2. 正则提取 var allData = {...};
        # 使用 [\s\S]*? 来跨行匹配大括号内的所有 JSON 内容
        pattern = r'var\s+allData\s*=\s*(\{[\s\S]*?\});'
        match = re.search(pattern, html_content)
        
        if not match:
            print("错误：未能找到凤凰网 allData 变量")
            return []

        # 3. 解析 JSON 数据
        json_str = match.group(1)
        real_data = json.loads(json_str)
        
        # 4. 提取 hotNews1 字段
        # 凤凰网通常有多个 hotNews 列表，hotNews1 一般对应核心要闻榜
        raw_news = real_data.get("hotNews1", [])
        
        result = []
        for hot in raw_news:
            # 凤凰网的 URL 可能是相对路径，但通常是绝对路径
            url_path = hot.get("url", "")
            
            result.append({
                "id": url_path,
                "title": hot.get("title"),
                "url": url_path,
                "extra": {
                    "date": hot.get("newsTime"),
                }
            })
            
        return result

    except Exception as e:
        print(f"获取凤凰网热榜失败: {e}")
        return []
