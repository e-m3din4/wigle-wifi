#!/usr/bin/env python3
import requests
import json
import argparse
import sys

def load_config():
    try:
        with open('config.json', 'r') as f:
            config = json.load(f)
        return config
    except Exception as e:
        print('Error loading config.json: ' + str(e))
        return None

def get_location(netid, config):
    # Keep your existing implementation here. This is a representative example.
    params = {'netid': netid}
    try:
        url = config.get('api_url')
        headers = {'Authorization': 'Bearer ' + config.get('api_key')} if config.get('api_key') else {}
        r = requests.get(url, params=params, headers=headers, timeout=10)
        data = r.json()
        if 'results' in data and len(data['results']) > 0:
            location = (data['results'][0]['trilat'], data['results'][0]['trilong'])
            return location
        else:
            print('No results found for', netid)
            return None
    except Exception as e:
        print('Error fetching location: ' + str(e))
        return None

def format_output(location, output_formats):
    """Format location data based on requested output formats"""
    lat, lon = location
    results = []

    for fmt in output_formats:
        if fmt == 'full-coordinate':
            results.append(f"({lat}, {lon})")
        elif fmt == 'latitude':
            results.append(str(lat))
        elif fmt == 'longitude':
            results.append(str(lon))
        elif fmt == 'google-maps':
            results.append(f"https://www.google.com/maps/place/{lat},{lon}")
    return results

def main():
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description='Wigle-WiFi - WiFi Access Point Trilateration Tool')
    parser.add_argument('--mac', type=str, help='WiFi MAC/BSSID to search for')
    parser.add_argument('--output', type=str, help='Output format(s): full-coordinate, latitude, longitude, google-maps (comma-separated)')
    args = parser.parse_args()

    config = load_config()
    if not config:
        return

    # Command-line mode
    if args.mac:
        if not args.output:
            print('Error: --output parameter is required when using --mac')
            sys.exit(1)

        # Parse output formats
        output_formats = [fmt.strip() for fmt in args.output.split(',')]
        valid_formats = ['full-coordinate', 'latitude', 'longitude', 'google-maps']

        for fmt in output_formats:
            if fmt not in valid_formats:
                print(f'Error: Invalid output format "{fmt}". Valid formats: {", ".join(valid_formats)}')
                sys.exit(1)

        # Get location
        location = get_location(args.mac, config)

        if location:
            results = format_output(location, output_formats)
            for result in results:
                print(result)
        else:
            sys.exit(1)

        return

    # Interactive mode -- show ASCII art once at startup
    print('|-----------------------------------------------------------|')
    print('|    Wigle-WiFi --- WiFi-Access Point Trilateration Tool    |')
    print('|-----------------------------------------------------------|')
    print('|    o .         odddkKKKKKKKKK K00 0KKKKK0OxdddoooolloO.   |')
    print('|   o.       .lddddOKKKKKKK0O 0K KKKKKKOkxk0kddooo ollooO   |')
    print('|  .        ,ddddx0KKKKKKKKK0 k0 0 0K0OO0kddxddoooo llld0.  |')
    print('|  c       :ddddd0KKKKKKKKKKK 00 0 00kddddd ddd oooollllkd  |')
    print('|  o,      cdddddx0KKKKKKKKKKKkKKKK Oddddd dddddo oo kkkkd0 |')
    print('|  x.     ;dddddddO0KKKKKKKKKKKKKK0k dddd ddddddooo okkkkkO |')
    print('|  d.    .ddddddddOkKKKKK0OkOOkO0  ddddd dddddddddddkkkkkkk |')
    print('|  d.    lddddddddkxk0KKKOddddd dOdddddddd ddddoooookkkkkkk |')
    print('|  o    .dddddddddddkKK0ddddd ddxxdddddddddd doooookkkkkklO |')
    print('|  .c    dddddddddddxOKKOddk0 dddxxkxdxddddddo oookkkkkccdd |')
    print('|   o   ,dddddddddddddxkOO0K0 dddddddxkxddddoooo kkkkkcclO. |')
    print('|   .o.  dddddddddddddddddxk0 0ddddddddddooooooo dddddccx.  |')
    print('|    l..oddddddddddddddddddddO ddddkOxxxddddool kkkkkcdl    |')
    print('|     .l.ooooddddddddddddddddddx xx000O00OOOOkk kkkkkcx     |')
    print('|      .codooooooodddddddddddddooo O00OOOOOOkk kxxoco       |')
    print('|         xkooooooooooooooooooooxkO OOOOOkkkkk xdodk        |')
    print('|           xkdooooooooooooooodOOOOOOO kkkkkx ddxk          |')
    print('|            .lkxokkkkkkkkkkkkkkkkkk kkxxx x dko            |')
    print('|                cxkdkkkkkkkkkkkkxkk xxdd dddk.             |')
    print('|                   .xcxxcxxdddoodxkkk  ooo                 |')
    print('|                                                           |')
    print('|-----------------------------------------------------------|')
    print('|                      1. Get location                      |')
    print('|                      2. Exit                              |')
    print('|-----------------------------------------------------------|')

    while True:
        choice = input('              Enter choice (1/2): ')

        if choice == '1':
            netid = input('Enter WiFi network MAC address: ')
            location = get_location(netid, config)

            if location:
                print('Location: ' + str(location))
                # print Google Maps URL
                lat, lon = location
                print('Google Maps URL:  https://www.google.com/maps/place/' + f"{lat},{lon}")
        elif choice == '2':
            break
        else:
            print('Error: invalid choice')

if __name__ == '__main__':
    main()
