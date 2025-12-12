import json

def export_stats(balls, filename="ball_stats.json"):
    output = []
    for ball in balls:
        ball_data = {
            "name": ball.name,
            "color": ball.color,
            "lifelines_created": ball.lifelines_created,
            "lifelines_cut": ball.lifelines_cut,
            "kills": ball.kills,
            "bounces": ball.bounces,
            "max_bounce_angle": ball.max_bounce_angle,
            "min_bounce_angle": ball.min_bounce_angle,
            "avg_lifeline_length": ball.avg_lifeline_length,
            "remaining_lifelines": len(ball.lifelines)
        }
        output.append(ball_data)
    with open(filename, "w") as f:
        json.dump(output, f, indent=4)
