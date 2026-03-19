DRIVERS = [
    {"name": "Rajesh Kumar",  "rating": 4.9, "trips": 1842, "complaint_rate": 0.8,  "badge": "Top Performer", "vehicle": "Tata Ace",        "photo": "👨‍✈️", "exp": "5 yrs", "id": "DRV001"},
    {"name": "Priya Desai",   "rating": 4.8, "trips": 1563, "complaint_rate": 0.5,  "badge": "Top Performer", "vehicle": "Tata 407",         "photo": "👩‍✈️", "exp": "6 yrs", "id": "DRV002"},
    {"name": "Suresh Patil",  "rating": 4.7, "trips": 1240, "complaint_rate": 1.2,  "badge": "Verified",      "vehicle": "Mahindra Bolero",  "photo": "🧑‍✈️", "exp": "3 yrs", "id": "DRV003"},
    {"name": "Amit Sharma",   "rating": 4.5, "trips": 987,  "complaint_rate": 2.1,  "badge": "Verified",      "vehicle": "Ashok Leyland",    "photo": "👨‍💼", "exp": "4 yrs", "id": "DRV004"},
    {"name": "Mohan Rao",     "rating": 3.9, "trips": 612,  "complaint_rate": 4.3,  "badge": None,            "vehicle": "Eicher Canter",    "photo": "👷",   "exp": "1 yr",  "id": "DRV005"},
]

VEHICLES = {
    "Two Wheeler":    {"icon": "🛵", "capacity": "up to 20 kg",   "base": 49,  "per_km": 2.0},
    "Small Truck":    {"icon": "🚐", "capacity": "up to 500 kg",  "base": 249, "per_km": 3.5},
    "Medium Truck":   {"icon": "🚛", "capacity": "up to 1.5 ton", "base": 499, "per_km": 5.0},
    "Large Truck":    {"icon": "🚚", "capacity": "up to 4 ton",   "base": 899, "per_km": 8.0},
    "Tempo Traveller":{"icon": "🚌", "capacity": "up to 750 kg",  "base": 349, "per_km": 4.0},
}

ITEMS = {
    "Sofa Set": 80, "Double Bed": 120, "Refrigerator": 70, "Washing Machine": 60,
    "TV (>40 inch)": 30, "Wardrobe": 90, "Dining Table": 60,
    "Boxes (each)": 10, "AC Unit": 50, "Office Desk": 40,
}

BOOKINGS = [
    {"id": "BK-8821", "from": "Koregaon Park", "to": "Viman Nagar",  "date": "Mar 14", "amount": 649,  "status": "Completed", "vehicle": "Small Truck",  "driver": "Rajesh Kumar"},
    {"id": "BK-8756", "from": "Camp",           "to": "Hadapsar",     "date": "Mar 10", "amount": 349,  "status": "Completed", "vehicle": "Two Wheeler",  "driver": "Priya Desai"},
    {"id": "BK-8690", "from": "Baner",          "to": "Wakad",        "date": "Feb 28", "amount": 1249, "status": "Completed", "vehicle": "Medium Truck", "driver": "Suresh Patil"},
    {"id": "BK-8641", "from": "Aundh",          "to": "Kothrud",      "date": "Feb 20", "amount": 499,  "status": "Cancelled", "vehicle": "Small Truck",  "driver": "Amit Sharma"},
]

VENDORS = [
    {"name": "QuickMove Packers",  "rating": 4.8, "reviews": 342, "price": 4500, "specialty": "Fragile items",  "badge": "Top Rated",  "since": "2018"},
    {"name": "SafeShift Movers",   "rating": 4.5, "reviews": 218, "price": 3800, "specialty": "Furniture",      "badge": "Verified",   "since": "2019"},
    {"name": "CityHaul Logistics", "rating": 4.2, "reviews": 189, "price": 3200, "specialty": "General goods",  "badge": None,         "since": "2020"},
    {"name": "ProPack & Move",     "rating": 4.7, "reviews": 276, "price": 4200, "specialty": "Electronics",    "badge": "Verified",   "since": "2017"},
]

SUPPORT_TICKETS = [
    {"id": "TKT-2847", "issue": "Driver requested extra ₹200 for tolls", "status": "Resolved",     "agent": "Meera S.", "created": "Mar 15", "eta": "Completed"},
    {"id": "TKT-2901", "issue": "Package damaged during transit",         "status": "In Progress",  "agent": "Rohit K.", "created": "Mar 17", "eta": "Mar 19"},
    {"id": "TKT-2934", "issue": "Driver did not arrive at pickup",        "status": "Open",         "agent": "—",        "created": "Mar 18", "eta": "Mar 20"},
]

NOTIFICATIONS = [
    {"icon": "✅", "color": "#10B981", "msg": "Driver Rajesh Kumar assigned to Trip BK-8904",      "time": "2 min ago",  "tag": "Trip"},
    {"icon": "📍", "color": "#06B6D4", "msg": "Driver reached pickup point – 12 Shivaji Nagar",   "time": "18 min ago", "tag": "Trip"},
    {"icon": "🚚", "color": "#3B82F6", "msg": "Your goods are on the way to Viman Nagar",         "time": "34 min ago", "tag": "Trip"},
    {"icon": "💰", "color": "#F59E0B", "msg": "₹50 cashback credited – On-time delivery reward",  "time": "1 hr ago",   "tag": "Payment"},
    {"icon": "🎉", "color": "#8B5CF6", "msg": "Delivery completed – Please rate your experience", "time": "2 hrs ago",  "tag": "Trip"},
    {"icon": "🏷️", "color": "#F43F5E", "msg": "Flash Sale: 20% off on weekend bookings",          "time": "5 hrs ago",  "tag": "Promo"},
]

DISPUTES = [
    {"id": "DSP-104", "issue": "Refrigerator damaged during transit",  "status": "Approved",      "amount": 8500, "date": "Mar 16", "proof": "3 photos"},
    {"id": "DSP-097", "issue": "Driver charged extra toll amount",     "status": "Under Review",  "amount": 200,  "date": "Mar 12", "proof": "1 screenshot"},
]

SAVED_ROUTES = [
    {"label": "Home ↔ Warehouse",     "from": "Koregaon Park", "to": "Bhosari MIDC",   "count": 8},
    {"label": "Office ↔ Client Site", "from": "Baner",         "to": "Hinjewadi IT Pk","count": 5},
]
