"""Polyline encoding/decoding utilities"""
import math

def encode_polyline(points, precision=5):
    """
    Encode polyline using Google's algorithm
    Args:
        points: List of [lat, lng] coordinates
        precision: Precision factor (5 for 1e-5)
    """
    factor = 10 ** precision
    output = []
    
    prev_lat, prev_lng = 0, 0
    
    for lat, lng in points:
        dlat = int(round((lat - prev_lat) * factor))
        dlng = int(round((lng - prev_lng) * factor))
        
        for value in [dlat, dlng]:
            value = ~(value << 1) if value < 0 else value << 1
            chunks = []
            while value >= 0x20:
                chunks.append((0x20 | (value & 0x1f)) + 63)
                value >>= 5
            chunks.append(value + 63)
            output.extend(chr(c) for c in chunks)
        
        prev_lat, prev_lng = lat, lng
    
    return ''.join(output)

def decode_polyline(polyline, precision=5):
    """
    Decode polyline using Google's algorithm
    Args:
        polyline: Encoded polyline string
        precision: Precision factor (5 for 1e-5)
    """
    factor = 10 ** precision
    points = []
    index = lat = lng = 0
    
    while index < len(polyline):
        result = 0
        shift = 0
        
        while True:
            b = ord(polyline[index]) - 63
            index += 1
            result |= (b & 0x1f) << shift
            shift += 5
            if b < 0x20:
                break
        
        dlat = ~result >> 1 if result & 1 else result >> 1
        lat += dlat
        
        result = 0
        shift = 0
        
        while True:
            b = ord(polyline[index]) - 63
            index += 1
            result |= (b & 0x1f) << shift
            shift += 5
            if b < 0x20:
                break
        
        dlng = ~result >> 1 if result & 1 else result >> 1
        lng += dlng
        
        points.append([lat / factor, lng / factor])
    
    return points

def simplify_polyline(points, tolerance=0.00001):
    """
    Simplify polyline using Douglas-Peucker algorithm
    Args:
        points: List of [lat, lng] coordinates
        tolerance: Simplification tolerance
    """
    if len(points) < 3:
        return points
    
    def perpendicular_distance(point, line_start, line_end):
        """Calculate perpendicular distance from point to line"""
        dx = line_end[1] - line_start[1]
        dy = line_end[0] - line_start[0]
        
        if dx == 0 and dy == 0:
            return math.sqrt((point[1] - line_start[1])**2 + (point[0] - line_start[0])**2)
        
        t = ((point[1] - line_start[1]) * dx + (point[0] - line_start[0]) * dy) / (dx*dx + dy*dy)
        t = max(0, min(1, t))
        
        proj_x = line_start[1] + t * dx
        proj_y = line_start[0] + t * dy
        
        return math.sqrt((point[1] - proj_x)**2 + (point[0] - proj_y)**2)
    
    max_distance = 0
    max_index = 0
    
    for i in range(1, len(points) - 1):
        distance = perpendicular_distance(points[i], points[0], points[-1])
        if distance > max_distance:
            max_distance = distance
            max_index = i
    
    if max_distance > tolerance:
        left = simplify_polyline(points[:max_index+1], tolerance)
        right = simplify_polyline(points[max_index:], tolerance)
        return left[:-1] + right
    else:
        return [points[0], points[-1]]
