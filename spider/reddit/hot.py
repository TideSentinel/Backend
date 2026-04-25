import requests

def fetch_reddit_hot(subreddit="all", count=50):
    """
    抓取 Reddit 热门帖子

    Args:
        subreddit: 板块名称，默认为 'all'（全站热门）
        count: 抓取数量

    Returns:
        标准格式的热点列表
    """
    url = f"https://www.reddit.com/r/{subreddit}/hot.json?limit={count}"

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36'
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)

        if response.status_code != 200:
            print(f"获取Reddit失败，状态码: {response.status_code}")
            return []

        data = response.json()
        posts = data['data']['children']

        # 转换为标准格式
        result = []
        for post in posts:
            info = post['data']
            result.append({
                "id": info.get('id', ''),
                "title": info.get('title', ''),
                "url": f"https://www.reddit.com{info.get('permalink', '')}",
                "mobileUrl": f"https://www.reddit.com{info.get('permalink', '')}",
                "extra": {
                    "score": info.get('score', 0),
                    "num_comments": info.get('num_comments', 0),
                    "author": info.get('author', ''),
                    "subreddit": info.get('subreddit', ''),
                    "created_utc": info.get('created_utc', 0)
                }
            })

        return result

    except Exception as e:
        print(f"获取Reddit失败: {e}")
        return []
