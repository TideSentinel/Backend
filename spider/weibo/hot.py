import requests
from bs4 import BeautifulSoup

def fetch_weibo_hot_search():
    base_url = "https://s.weibo.com"
    url = f"{base_url}/top/summary?cate=realtimehot"
    
    # 模拟浏览器请求头
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
        "Referer": url,
        # 注意：此 Cookie 具有时效性，失效后需从浏览器重新获取
        "Cookie": "SUB=_2AkMWIuNSf8NxqwJRmP8dy2rhaoV2ygrEieKgfhKJJRMxHRl-yT9jqk86tRB6PaLNvQZR6zYUcYVT1zSjoSreQHidcUq7"
    }

    try:
        # 发送 GET 请求
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # 如果状态码不是 200，抛出异常
        
        # 使用 BeautifulSoup 解析 HTML
        soup = BeautifulSoup(response.text, "html.parser")
        
        # 定位热搜表格行，slice(1) 在 Python 中对应 [1:]
        rows = soup.select("#pl_top_realtimehot table tbody tr")[1:]
        
        hot_news = []
        
        # 图标映射字典
        flag_map = {
            "新": "https://simg.s.weibo.com/moter/flags/1_0.png",
            "热": "https://simg.s.weibo.com/moter/flags/2_0.png",
            "爆": "https://simg.s.weibo.com/moter/flags/4_0.png"
        }

        for row in rows:
            # 查找 td.td-02 下的 a 标签
            link_tag = row.select_one("td.td-02 a")
            
            if link_tag:
                title = link_tag.get_text(strip=True)
                href = link_tag.get("href")
                
                # 过滤掉无效链接
                if title and href and "javascript:void(0);" not in href:
                    # 查找热度标签
                    flag_tag = row.select_one("td.td-03")
                    flag_text = flag_tag.get_text(strip=True) if flag_tag else ""
                    icon_url = flag_map.get(flag_text)
                    
                    # 构造数据结构
                    item = {
                        "id": title,
                        "title": title,
                        "url": f"{base_url}{href}",
                        "mobileUrl": f"{base_url}{href}",
                        "extra": {
                            "icon": {"url": icon_url, "scale": 1.5} if icon_url else None
                        }
                    }
                    hot_news.append(item)
                    
        return hot_news

    except Exception as e:
        print(f"抓取失败: {e}")
        return []
