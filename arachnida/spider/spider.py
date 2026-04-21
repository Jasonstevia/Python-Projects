import requests
import argparse
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from pathlib import PurePosixPath
import os

def	parse_args(args):
	if args.recursive:
		if args.level is None:
			args.level = 5
		else:
			if args.level < 0:
				return -1
	else:
		args.level = 0

def parse_html(url):
	r = requests.get(url, timeout=10)
	r.raise_for_status()
	html = r.text
	soup = BeautifulSoup(html, "lxml")
	return soup

def parse_images(parse_url, soup):
	srcs = []
	image_urls = []
	allowed = {".jpg", ".jpeg", ".png", ".gif", ".bmp"}

	imgs = soup.find_all("img")
	for img in imgs:
		src = img.get("src")
		if src:
			srcs.append(src.strip())
	for src in srcs:
		u = urljoin(parse_url, src)
		if urlparse(u).scheme in ("http", "https"):
			ext = PurePosixPath(urlparse(u).path).suffix.lower()
			if ext in allowed:
				image_urls.append(u)
	return image_urls

def parse_links(page_url, soup, start_host):
	hrefs = []
	links_urls = []

	links = soup.find_all("a")
	for link in links:
		href = link.get("href")
		if href:
			hrefs.append(href.strip())
	for href in hrefs:
		u = urljoin(page_url, href)
		if href.startswith("#") or urlparse(u).netloc != start_host:
			continue
		if urlparse(u).scheme in ('http', 'https'):
			links_urls.append(u)
	return links_urls

def download_images(image_urls, path):
	os.makedirs(path, exist_ok=True)
	for url in image_urls:
		filename = url.split("/")[-1]
		fd = os.path.join(path, filename)
		try:
			r = requests.get(url, timeout=10)
			r.raise_for_status()
			with open(fd, "wb") as f:
				f.write(r.content)
			print(f"Downloaded {filename}")
		except Exception as e:
			print(f"Failed to download {url}: {e}")

def recursion(args):
	start_url = args.url
	start_host = urlparse(args.url).netloc
	max_depth = args.level
	visited_pages= set()
	seen_images = set()
	depth = 0
	stack_pages = [(start_url, depth)]

	while stack_pages:
		page_url, depth = stack_pages.pop()
		if page_url in visited_pages:
			continue
		visited_pages.add(page_url)
		soup = parse_html(page_url)
		if not soup:
			continue
		image_urls = parse_images(page_url, soup)
		for u in image_urls:
			if u in seen_images:
				continue
			seen_images.add(u)
			download_images([u], args.path)
		if depth < max_depth:
			links = parse_links(page_url, soup, start_host)
			for link_url in links:
				if link_url not in visited_pages:
					stack_pages.append((link_url, depth + 1))

def	main():
	parser = argparse.ArgumentParser()
	parser.add_argument(
		'-r', '--recursive',
		action = 'store_true',
		help = 'recursively downloads the images in a URL received as a parameter'
	)
	parser.add_argument(
		'-l', '--level',
		type = int,
		default = None,
		metavar = "N",
		help = 'indicates the maximum depth level of the recursive download'
	)
	parser.add_argument(
		'-p', '--path',
		type = str,
		default='./data/',
		metavar='DIR',
		help = 'indicates the path where the downloaded files will be saved'
	)
	parser.add_argument(
		'url',
		type = str,
		help = "the URL that needs to be parsed"
	)
	args = parser.parse_args()
	parse_args(args)
	if args.recursive:
		recursion(args)
	else:
		soup = parse_html(args.url)
		images = parse_images(args.url, soup)
		download_images(images, args.path)

if __name__ == "__main__":
	main()