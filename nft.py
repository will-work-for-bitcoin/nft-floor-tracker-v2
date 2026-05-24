#!/usr/bin/env python3
"""
NFT Floor Tracker - Monitor NFT collection floor prices
Tracks OpenSea and Rarible collection data

BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9
"""
import json
import urllib.request
import sys
from datetime import datetime

def get_opensea_collections():
    """Get trending collections from OpenSea API"""
    url = "https://api.opensea.io/api/v2/collections?limit=20&order_by=floor_price&asset_owner_count=1"
    req = urllib.request.Request(url, headers={'Accept': 'application/json', 'X-API-KEY': 'demo'})
    with urllib.request.urlopen(req, timeout=15) as response:
        return json.loads(response.read())

def get_collection_stats(collection_slug):
    """Get stats for a specific collection"""
    url = f"https://api.opensea.io/api/v1/collection/{collection_slug}"
    req = urllib.request.Request(url, headers={'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=10) as response:
        return json.loads(response.read())

def display_nft_report():
    """Display NFT market report"""
    print("=" * 70)
    print("NFT FLOOR PRICE TRACKER")
    print(f"Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Major collections to track
    collections = [
        "cryptopunks",
        "boredapeyachtclub",
        "mutant-ape-yacht-club",
        "azuki",
        "doodles-official",
        "clonex",
        "proof-moonbirds",
    ]
    
    print(f"\n{'Collection':<25} {'Floor (ETH)':>12} {'Volume (24h)':>15} {'Owners':>10}")
    print("-" * 65)
    
    for slug in collections:
        try:
            stats = get_collection_stats(slug)
            floor = stats.get('stats', {}).get('floor_price', 0)
            volume = stats.get('stats', {}).get('one_day_volume', 0)
            owners = stats.get('stats', {}).get('num_owners', 0)
            
            print(f"{slug:<25} {floor:>12.4f} {volume:>15.2f} {owners:>10}")
        except Exception as e:
            print(f"{slug:<25} {'Error':>12}")
    
    print(f"\nBTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9")

def main():
    display_nft_report()

if __name__ == "__main__":
    main()
