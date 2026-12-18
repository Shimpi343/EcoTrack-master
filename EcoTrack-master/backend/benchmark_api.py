
import time
import json
import math
import statistics
import urllib.request
import urllib.error

from auth_utils import create_access_token

BASE_URL = "http://127.0.0.1:8000"
USER_ID = 13

WARMUP = 5
TOTAL_REQUESTS = 30


def main():
    print("\n===== ECOTRACK API BENCHMARK =====")

    # Generate JWT locally for the confirmed account
    token = create_access_token({"user_id": USER_ID})

    print("Account ID:", USER_ID)
    print("Generating authentication token...")

    url = BASE_URL + "/api/predict"

    request = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        },
        method="POST"
    )

    def make_request():
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))

    # Warm-up
    print("\nRunning warm-up requests...")

    try:
        for _ in range(WARMUP):
            make_request()

    except urllib.error.HTTPError as error:
        print("API returned HTTP error:", error.code)
        print(error.read().decode("utf-8"))
        return

    except Exception as error:
        print("Connection error:", error)
        return

    print("Warm-up completed.")

    # Benchmark
    print(f"\nBenchmarking {TOTAL_REQUESTS} requests...")

    times = []
    failures = 0

    for i in range(TOTAL_REQUESTS):
        start = time.perf_counter()

        try:
            make_request()
            elapsed = (time.perf_counter() - start) * 1000
            times.append(elapsed)

        except Exception as error:
            failures += 1
            print(f"Request {i + 1} failed: {error}")

    if not times:
        print("No successful requests. Benchmark unavailable.")
        return

    sorted_times = sorted(times)
    p95_index = math.ceil(0.95 * len(sorted_times)) - 1

    print("\n========== RESULTS ==========")
    print("Successful requests:", len(times))
    print("Failed requests:", failures)
    print(f"Success rate: {len(times) / TOTAL_REQUESTS * 100:.2f}%")
    print(f"Average latency: {statistics.mean(times):.2f} ms")
    print(f"Median latency: {statistics.median(times):.2f} ms")
    print(f"P95 latency: {sorted_times[p95_index]:.2f} ms")
    print(f"Minimum latency: {min(times):.2f} ms")
    print(f"Maximum latency: {max(times):.2f} ms")
    print("=============================")


if __name__ == "__main__":
    main()
