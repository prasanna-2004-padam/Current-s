import os
import json
import time
import requests
from django.shortcuts import render
from django.http import JsonResponse

# Simple directory-based or file-based cache for rates to avoid rate limits and keep response time low
CACHE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rates_cache.json')
CACHE_DURATION = 3600  # 1 hour in seconds

# Hardcoded fallback rates (as of mid-2026 ballpark) just in case the system has no internet access
FALLBACK_RATES = {
    "USD": 1.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "INR": 83.50,
    "JPY": 156.20,
    "AUD": 1.50,
    "CAD": 1.36,
    "CHF": 0.91,
    "CNY": 7.24,
    "HKD": 7.80,
    "NZD": 1.63,
    "SGD": 1.35,
    "KRW": 1360.0,
    "MXN": 16.70,
    "BRL": 5.15,
    "RUB": 90.0,
    "ZAR": 18.20,
    "AED": 3.67,
    "SAR": 3.75,
}

# Full names of currencies for friendly UI drop-downs
CURRENCY_NAMES = {
    "USD": "United States Dollar",
    "EUR": "Euro",
    "GBP": "British Pound Sterling",
    "INR": "Indian Rupee",
    "JPY": "Japanese Yen",
    "AUD": "Australian Dollar",
    "CAD": "Canadian Dollar",
    "CHF": "Swiss Franc",
    "CNY": "Chinese Yuan",
    "HKD": "Hong Kong Dollar",
    "NZD": "New Zealand Dollar",
    "SGD": "Singapore Dollar",
    "KRW": "South Korean Won",
    "MXN": "Mexican Peso",
    "BRL": "Brazilian Real",
    "RUB": "Russian Ruble",
    "ZAR": "South African Rand",
    "AED": "United Arab Emirates Dirham",
    "SAR": "Saudi Riyal",
    "AFN": "Afghan Afghani",
    "ALL": "Albanian Lek",
    "AMD": "Armenian Dram",
    "ANG": "Netherlands Antillean Guilder",
    "AOA": "Angolan Kwanza",
    "ARS": "Argentine Peso",
    "AWG": "Aruban Florin",
    "AZN": "Azerbaijani Manat",
    "BAM": "Bosnia-Herzegovina Convertible Mark",
    "BBD": "Barbadian Dollar",
    "BDT": "Bangladeshi Taka",
    "BGN": "Bulgarian Lev",
    "BHD": "Bahraini Dinar",
    "BIF": "Burundian Franc",
    "BMD": "Bermudian Dollar",
    "BND": "Brunei Dollar",
    "BOB": "Bolivian Boliviano",
    "BSD": "Bahamian Dollar",
    "BTN": "Bhutanese Ngultrum",
    "BWP": "Botswanan Pula",
    "BYN": "Belarusian Ruble",
    "BZD": "Belize Dollar",
    "CDF": "Congolese Franc",
    "CLP": "Chilean Peso",
    "COP": "Colombian Peso",
    "CRC": "Costa Rican Colón",
    "CUP": "Cuban Peso",
    "CVE": "Cape Verdean Escudo",
    "CZK": "Czech Koruna",
    "DJF": "Djiboutian Franc",
    "DKK": "Danish Krone",
    "DOP": "Dominican Peso",
    "DZD": "Algerian Dinar",
    "EGP": "Egyptian Pound",
    "ERN": "Eritrean Nakfa",
    "ETB": "Ethiopian Birr",
    "FJD": "Fijian Dollar",
    "FKP": "Falkland Islands Pound",
    "FOK": "Faroese Króna",
    "GEL": "Georgian Lari",
    "GGP": "Guernsey Pound",
    "GHS": "Ghanaian Cedi",
    "GIP": "Gibraltar Pound",
    "GMD": "Gambian Dalasi",
    "GNF": "Guinean Franc",
    "GTQ": "Guatemalan Quetzal",
    "GYD": "Guyanese Dollar",
    "HNL": "Honduran Lempira",
    "HRK": "Croatian Kuna",
    "HTG": "Haitian Gourde",
    "HUF": "Hungarian Forint",
    "IDR": "Indonesian Rupiah",
    "ILS": "Israeli New Shekel",
    "IMP": "Manx Pound",
    "IQD": "Iraqi Dinar",
    "IRR": "Iranian Rial",
    "ISK": "Icelandic Króna",
    "JEP": "Jersey Pound",
    "JMD": "Jamaican Dollar",
    "JOD": "Jordanian Dinar",
    "KES": "Kenyan Shilling",
    "KGS": "Kyrgystani Som",
    "KHR": "Cambodian Riel",
    "KID": "Kiribati Dollar",
    "KMF": "Comorian Franc",
    "KPW": "North Korean Won",
    "KWD": "Kuwaiti Dinar",
    "KYD": "Cayman Islands Dollar",
    "KZT": "Kazakhstani Tenge",
    "LAK": "Laotian Kip",
    "LBP": "Lebanese Pound",
    "LKR": "Sri Lankan Rupee",
    "LRD": "Liberian Dollar",
    "LSL": "Lesotho Loti",
    "LYD": "Libyan Dinar",
    "MAD": "Moroccan Dirham",
    "MDL": "Moldovan Leu",
    "MGA": "Malagasy Ariary",
    "MKD": "Macedonian Denar",
    "MMK": "Myanmar Kyat",
    "MNT": "Mongolian Tughrik",
    "MOP": "Macanese Pataca",
    "MRU": "Mauritanian Ouguiya",
    "MUR": "Mauritian Rupee",
    "MVR": "Maldivian Rufiyaa",
    "MWK": "Malawian Kwacha",
    "MYR": "Malaysian Ringgit",
    "MZN": "Mozambican Metical",
    "NAD": "Namibian Dollar",
    "NGN": "Nigerian Naira",
    "NIO": "Nicaraguan Córdoba",
    "NOK": "Norwegian Krone",
    "NPR": "Nepalese Rupee",
    "OMR": "Oman Rial",
    "PAB": "Panamanian Balboa",
    "PEN": "Peruvian Sol",
    "PGK": "Papua New Guinean Kina",
    "PHP": "Philippine Peso",
    "PKR": "Pakistani Rupee",
    "PLN": "Polish Zloty",
    "PYG": "Paraguayan Guaraní",
    "QAR": "Qatari Riyal",
    "RON": "Romanian Leu",
    "RSD": "Serbian Dinar",
    "RWF": "Rwandan Franc",
    "SBD": "Solomon Islands Dollar",
    "SCR": "Seychellois Rupee",
    "SDG": "Sudanese Pound",
    "SEK": "Swedish Krona",
    "SHP": "St. Helena Pound",
    "SLE": "Sierra Leonean Leone",
    "SLL": "Sierra Leonean Leone",
    "SOS": "Somali Shilling",
    "SRD": "Surinamese Dollar",
    "SSP": "South Sudanese Pound",
    "STN": "São Tomé and Príncipe Dobra",
    "SYP": "Syrian Pound",
    "SZL": "Swazi Lilangeni",
    "THB": "Thai Baht",
    "TJS": "Tajikistani Somoni",
    "TMT": "Turkmenistani Manat",
    "TND": "Tunisian Dinar",
    "TOP": "Tongan Paʻanga",
    "TRY": "Turkish Lira",
    "TTD": "Trinidad and Tobago Dollar",
    "TVD": "Tuvaluan Dollar",
    "TWD": "New Taiwan Dollar",
    "TZS": "Tanzanian Shilling",
    "UAH": "Ukrainian Hryvnia",
    "UGX": "Ugandan Shilling",
    "UYU": "Uruguayan Peso",
    "UZS": "Uzbekistani Som",
    "VES": "Venezuelan Bolívar Soberano",
    "VND": "Vietnamese Dong",
    "VUV": "Vanuatu Vatu",
    "WST": "Samoan Tala",
    "XAF": "Central African CFA Franc",
    "XCD": "East Caribbean Dollar",
    "XDR": "Special Drawing Rights",
    "XOF": "West African CFA Franc",
    "XPF": "CFP Franc",
    "YER": "Yemeni Rial",
    "ZMW": "Zambian Kwacha",
    "ZWL": "Zimbabwean Dollar"
}

def get_live_rates(base_currency):
    """
    Fetches the live exchange rates for a given base currency.
    Uses local cache if available and fresh (less than CACHE_DURATION).
    """
    now = time.time()
    
    # Try reading from cache first
    cache_data = {}
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, 'r') as f:
                cache_data = json.load(f)
        except Exception:
            pass

    # If the base currency is cached and it's fresh, use it
    if base_currency in cache_data:
        entry = cache_data[base_currency]
        if now - entry.get('timestamp', 0) < CACHE_DURATION:
            return entry.get('rates'), "cached"

    # Otherwise, fetch from external API
    url = f"https://open.er-api.com/v6/latest/{base_currency}"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get("result") == "success":
                rates = data.get("rates")
                
                # Update cache
                cache_data[base_currency] = {
                    'timestamp': now,
                    'rates': rates
                }
                try:
                    with open(CACHE_FILE, 'w') as f:
                        json.dump(cache_data, f)
                except Exception:
                    pass
                
                return rates, "live"
        
        # If API returned failure, or non-200 code
        raise Exception("API error")
    except Exception as e:
        # Fall back to cache even if expired
        if base_currency in cache_data:
            return cache_data[base_currency].get('rates'), "expired_cache"
        
        # If base is USD, we can use the hardcoded fallback
        if base_currency == "USD":
            return FALLBACK_RATES, "fallback"
        
        # Otherwise, try converting via USD fallback if possible
        usd_rates = FALLBACK_RATES
        if base_currency in usd_rates:
            base_rate_in_usd = usd_rates[base_currency]
            rates = {cur: (rate / base_rate_in_usd) for cur, rate in usd_rates.items()}
            return rates, "derived_fallback"
            
        # Return fallback USD rates as absolute last resort
        return FALLBACK_RATES, "fallback"

def index(request):
    """
    Renders the main currency converter page with preloaded currency list.
    """
    context = {
        'currencies': sorted([{'code': code, 'name': name} for code, name in CURRENCY_NAMES.items()], key=lambda x: x['name'])
    }
    return render(request, 'converter/index.html', context)

def convert_currency(request):
    """
    API endpoint that accepts GET parameters: from, to, amount.
    Returns JSON response with converted value and status.
    """
    from_curr = request.GET.get('from', 'USD').upper()
    to_curr = request.GET.get('to', 'EUR').upper()
    
    try:
        amount = float(request.GET.get('amount', 1))
    except ValueError:
        return JsonResponse({'error': 'Invalid amount value.'}, status=400)
    
    if from_curr not in CURRENCY_NAMES or to_curr not in CURRENCY_NAMES:
        return JsonResponse({'error': 'Invalid currency code.'}, status=400)
        
    rates, source = get_live_rates(from_curr)
    
    if rates and to_curr in rates:
        rate = rates[to_curr]
        result = amount * rate
        return JsonResponse({
            'success': True,
            'from': from_curr,
            'to': to_curr,
            'amount': amount,
            'rate': rate,
            'result': round(result, 4),
            'source': source,
            'last_update': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())
        })
    else:
        return JsonResponse({'error': 'Unable to fetch exchange rates.'}, status=500)

def get_rates(request):
    """
    API endpoint that returns rates for a base currency.
    """
    base = request.GET.get('base', 'USD').upper()
    if base not in CURRENCY_NAMES:
        return JsonResponse({'error': 'Invalid currency code.'}, status=400)
        
    rates, source = get_live_rates(base)
    if rates:
        return JsonResponse({
            'success': True,
            'base': base,
            'rates': rates,
            'source': source,
            'last_update': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())
        })
    else:
        return JsonResponse({'error': 'Unable to fetch exchange rates.'}, status=500)
