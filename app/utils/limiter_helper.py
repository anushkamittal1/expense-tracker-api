from slowapi.util import get_remote_address
from app.utils.limiter import limiter

def limit_all_routes(router, rate: str):
    for route in router.routes:
        print("*"*100)
        print(route)
        if hasattr(route, "endpoint"):
            print('#'*100)
            route.endpoint = limiter.limit(rate)(route.endpoint)
