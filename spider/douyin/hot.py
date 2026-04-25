import requests

def fetch_douyin_hot():
    # 1. 初始化 Session (它可以自动保存并发送 Cookie)
    session = requests.Session()
    
    # 定义通用的浏览器请求头
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Referer": "https://www.douyin.com/"
    }
    
    try:
        # 2. 模拟原代码中的获取 Cookie 步骤
        # 访问登录页或首页以获取初始的 Set-Cookie
        session.get("https://login.douyin.com/", headers=headers, timeout=10)
        
        # 3. 请求抖音热搜 API 接口
        api_url = "https://www.douyin.com/aweme/v1/web/hot/search/list/?device_platform=webapp&aid=6383&channel=channel_pc_web&detail_list=1"
        response = session.get(api_url, headers=headers, timeout=10)
        
        # 检查 HTTP 状态码
        response.raise_for_status()
        
        # 4. 解析 JSON 数据 (对应原代码的 map 操作)
        data = response.json()
        word_list = data.get("data", {}).get("word_list", [])
        
        result = []
        for item in word_list:
            sentence_id = item.get("sentence_id")
            result.append({
                "id": sentence_id,
                "title": item.get("word"),
                "url": f"https://www.douyin.com/hot/{sentence_id}"
            })
            
        return result

    except Exception as e:
        print(f"获取抖音热搜失败: {e}")
        return []
