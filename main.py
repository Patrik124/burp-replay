import argparse
import os
import requests
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("-u", "--base-url", help="Web app URL.", required=True)
parser.add_argument("-p", "--proxy", help="HTTP/HTTPS proxy", required=False)
parser.add_argument("-c", "--count", help="Repeat how many times", required=True)
#parser.add_argument("-d", "--directory", help="Directory with requests to be replayed. By default it looks into ./examples/*.", required=False)
args = parser.parse_args()

if not args.count.isnumeric():
    print("Count is not number.")
    exit()

def scan_dir(directory):
    """
    Scans directory and returns list of files with full path.
    """
    entries = []
    with os.scandir(directory) as d:
        for entry in d:
            if entry.is_file():
                entries.append(entry.path)

    entries = sorted(entries)
    return entries


def parse_headers(headers_string):
    headers = headers_string.splitlines()
    method = headers[0].split(b" ")[0]
    path = headers[0].split(b" ")[1]
    headers = headers[1:] # Remove Method and path

    parsed_headers = {}
    for header_string in headers:
        if b":" not in header_string:
            continue
        header, value = header_string.split(b": ", 1)
        parsed_headers[header] = value

    return {
        "method": method,
        "path": path,
        "headers": parsed_headers
    }



def read_request_file(file):
    """
    Splits HTTP request file into headers, separator and body.
    Tries different possible sepatator variants.
    """
    file_bytes = Path(file).read_bytes()
    head, sep, body = file_bytes.partition(b"\r\n\r\n")
    if not sep:
        head, sep, body = file_bytes.partition(b"\n\n")

    parsed_headers = parse_headers(head)

    return {
        "method": parsed_headers["method"],
        "path": parsed_headers["path"],
        "headers" : parsed_headers["headers"],
        "body" : body
    }


examples_folder = os.getcwd() + "/examples/"

request_files = scan_dir(examples_folder)

for i in range(int(args.count)):
    for request_file in request_files:
        parsed_request = read_request_file(request_file)
        url = f"{args.base_url}{parsed_request['path'].decode()}"
        response = requests.request(parsed_request["method"], 
            headers=parsed_request["headers"],
            data=parsed_request["body"],
            url=url
        )
        file_name = os.path.basename(request_file)
        print(f"[{i}] {file_name} -> {response.status_code} {len(response.content)} bytes. ")

