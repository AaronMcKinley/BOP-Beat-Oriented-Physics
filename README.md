# BOP – Beat-Oriented Physics

**Balls Bouncing Wildly: Beat Edition**  
A generative physics animation where balls bounce inside a circle, attach strings to the edges, and are eliminated based on collisions. Designed to be synced with music for social media shorts and reels.

---

## Project Structure

BOP/
├─ data/ # Audio files, images, fonts
├─ frames/ # Exported frames for video assembly
├─ sketches/ # Processing Python-mode sketches
├─ README.md # Project instructions
├─ .gitignore # Ignored files

markdown
Copy code

---

## Getting Started

1. **Install Processing**  
   Download and install Processing from [https://processing.org/download/](https://processing.org/download/)  

2. **Enable Python Mode**  
   - Open Processing → Switch to **Python Mode** in the dropdown menu at the top right  

3. **Open Sketch**  
   - Open a sketch from `sketches/` (e.g., `bouncing_balls.py`)  

4. **Run Sketch**  
   - Press **Run** in Processing  
   - Balls should bounce inside a circle with strings attached to the edges  

5. **Export Frames (Optional)**  
   - Toggle frame export in the sketch to save PNG frames to `frames/`  
   - Combine frames into a video using `ffmpeg`  

---

## Credits

- Music and beat-sync tracks should be **creator-safe** (e.g., [NoCopyrightSounds](https://ncs.io))  
- Make sure to credit the track in your social media posts.

---

## License

This project is for personal and educational use. See LICENSE for more details (if needed).