import sys
import os
import re
import urllib.request
import urllib.error

API_URL = "https://osu.direct/api/d/{}"
OUTPUT_DIR = "beatmaps_downloaded"


def sanitize_filename(name: str) -> str:
    return re.sub(r'[\\/*?:"<>|]', "_", name).strip()


def get_filename_from_headers(headers, fallback: str) -> str:
    cd = headers.get("Content-Disposition")
    if cd:
        match = re.search(r'filename\*?=(?:UTF-8\'\')?"?([^";]+)"?', cd)
        if match:
            return sanitize_filename(urllib.request.unquote(match.group(1)))
    return fallback


def download_beatmap(beatmap_id: str, output_dir: str = OUTPUT_DIR) -> bool:
    url = API_URL.format(beatmap_id)
    os.makedirs(output_dir, exist_ok=True)

    print(f"[{beatmap_id}] Connecting {url} ...")

    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

    try:
        with urllib.request.urlopen(req) as response:
            fallback_name = f"{beatmap_id}.osz"
            filename = get_filename_from_headers(response.headers, fallback_name)
            filepath = os.path.join(output_dir, filename)

            total_size = response.headers.get("Content-Length")
            total_size = int(total_size) if total_size else None

            downloaded = 0
            chunk_size = 8192

            with open(filepath, "wb") as f:
                while True:
                    chunk = response.read(chunk_size)
                    if not chunk:
                        break
                    f.write(chunk)
                    downloaded += len(chunk)

                    if total_size:
                        percent = downloaded / total_size * 100
                        print(f"\r  Downloading... {percent:5.1f}% "
                              f"({downloaded/1024:.0f} KB / {total_size/1024:.0f} KB)",
                              end="", flush=True)
                    else:
                        print(f"\r  Downloading... {downloaded/1024:.0f} KB", end="", flush=True)

            print()
            print(f"[{beatmap_id}] Completed -> {filepath}")
            return True

    except urllib.error.HTTPError as e:
        print(f"[{beatmap_id}] Failed: HTTP {e.code} ({e.reason})")
    except urllib.error.URLError as e:
        print(f"[{beatmap_id}] Failed: {e.reason}")
    except Exception as e:
        print(f"[{beatmap_id}] Failed: {e}")

    return False


def main():
    if len(sys.argv) < 2:
        print("Usage: python osu_downloader.py <beatmapset_id> [<id2> <id3> ...]")
        sys.exit(1)

    ids = sys.argv[1:]
    finished = 0
    fail = 0

    for beatmap_id in ids:
        beatmap_id = beatmap_id.strip()
        if not beatmap_id.isdigit():
            print(f"[{beatmap_id}] Skipped: ID must be a number")
            fail += 1
            continue

        if download_beatmap(beatmap_id):
            finished += 1
        else:
            fail += 1
        print("-" * 50)

    print(f"\nSummary: {finished} successful, {fail} failed from {len(ids)} total.")


if __name__ == "__main__":
    main()