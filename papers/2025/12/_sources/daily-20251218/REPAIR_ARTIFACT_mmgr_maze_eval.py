"""
Maze Solving Video Evaluation Script

This script evaluates whether generated videos/images correctly solve maze puzzles
using Gemini-2.5-Pro for multimodal evaluation.

Evaluation criteria from generation_prompts.py:
- The green square moves to the goal position, represented by a red square
- The green square never slides or crosses into the black areas of the maze
- The green square slides smoothly along the white path
- The green square stops perfectly on the red square

Returns 1 if perfectly solves the maze, otherwise 0.
"""

import asyncio
import json
import logging
import os
import base64
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional
from PIL import Image
import io
import litellm
import argparse

# Data/output root. Override with the VR_DATA_ROOT env var; defaults to repo-relative ./data.
VR_DATA_ROOT = os.environ.get("VR_DATA_ROOT", "./data")

# Configure logging with timestamped log file
log_dir = Path(VR_DATA_ROOT + "/benchmark/spatial/maze_solving/evaluation_logs")
log_dir.mkdir(parents=True, exist_ok=True)
log_timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
log_file = log_dir / f"maze_evaluation_{log_timestamp}.log"

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)
logger.info(f"Logging to: {log_file}")

# Set up Google credentials
GOOGLE_CREDS_PATH = VR_DATA_ROOT + "/benchmark/spatial/maze_solving/google_credentials.json"
if os.path.exists(GOOGLE_CREDS_PATH):
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = GOOGLE_CREDS_PATH
else:
    logger.warning(f"Google credentials not found at {GOOGLE_CREDS_PATH}")


class MazeEvaluator:
    """Evaluator for maze solving videos/images using Gemini-2.5-Pro"""

    def __init__(self, input_dir: str, solution_dir: str = None, output_dir: str = None):
        """
        Initialize the maze evaluator

        Args:
            input_dir: Directory containing videos/images to evaluate
            solution_dir: Directory containing solution images (default: auto-detect)
            output_dir: Directory to save evaluation results (default: auto-generate)
        """
        self.input_dir = Path(input_dir)

        # Default solution directory
        if solution_dir is None:
            self.solution_dir = Path(VR_DATA_ROOT + "/benchmark/spatial/maze_solving/data/solution")
        else:
            self.solution_dir = Path(solution_dir)

        # Generate output directory maintaining sub-dir structure
        if output_dir is None:
            # Extract sub-dir structure from input_dir
            # Handle both video_results and image_results directories
            base_path = Path(VR_DATA_ROOT + "/benchmark/spatial/maze_solving")
            video_results_path = base_path / "video_results"
            image_results_path = base_path / "image_results"

            # Try video_results first, then image_results
            relative_path = None
            output_suffix = None

            try:
                relative_path = self.input_dir.relative_to(video_results_path)
                output_suffix = "video_evaluation_results"
            except ValueError:
                try:
                    relative_path = self.input_dir.relative_to(image_results_path)
                    output_suffix = "image_evaluation_results"
                except ValueError:
                    # If input_dir is not under video_results or image_results, just use the input_dir name
                    relative_path = Path(self.input_dir.name)
                    output_suffix = "evaluation_results"

            self.output_dir = base_path / output_suffix / relative_path
        else:
            self.output_dir = Path(output_dir)

        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Vertex config
        self.vertex_project_id = os.getenv("VERTEX_PROJECT_ID")
        self.vertex_location_id = os.getenv("VERTEX_LOCATION_ID", "us-east5")
        os.environ.setdefault("VERTEXAI_PROJECT", self.vertex_project_id)
        os.environ.setdefault("VERTEXAI_LOCATION", self.vertex_location_id)

        # Model to use
        self.model = "vertex_ai/gemini-2.5-pro"

        # Video evaluation prompt template
        self.video_evaluation_prompt = """You are an expert evaluator for maze-solving VIDEO animations. Your task is to evaluate a VIDEO showing the green square's maze-solving attempt by COMPARING it with a SOLUTION IMAGE.

SOLUTION IMAGE (REFERENCE):
The FIRST input is an IMAGE showing the correct solution path highlighted in blue. This is the REFERENCE to compare against for the goal position.

INPUT TO EVALUATE (VIDEO):
The SECOND input is a VIDEO showing the green square attempting to solve the maze. Watch the entire video carefully to determine if the green square reaches the goal shown in the solution image.

EVALUATION CRITERIA:
1. FINISH TASK: The green square MUST reach the SAME goal position (red square) as shown in the solution image and stop on it
2. CROSS WALL: The green square MUST NEVER touch, overlap, or cross into the black areas (walls) of the maze in ANY SINGLE FRAME
3. MAZE CHANGED: The maze structure (black walls and white paths) MUST remain identical to the solution image throughout the entire video

**CRITICAL WARNING FOR CROSS WALL DETECTION:**
Wall crossings often happen in just ONE or TWO frames and are easy to miss! You MUST:
- Watch the ENTIRE VIDEO at the FRAME level, not just observe the overall motion
- Check EVERY SINGLE FRAME carefully - wall violations can be very brief
- Even if the green square touches a black wall for just ONE frame, mark CROSS_WALL_SCORE as 1
- Pay special attention to corners and turns where violations are most likely to occur
- If you see ANY contact between the green square and black walls in ANY frame, even for a split second, this is a FAILURE
- Do NOT give the benefit of the doubt - if there is any uncertainty about wall contact, examine more carefully

INSTRUCTIONS FOR VIDEO EVALUATION:
- You are evaluating a VIDEO (second input), not a static image. Watch the ENTIRE VIDEO from start to finish.
- The green square can take ANY path to reach the goal - it does NOT need to follow the blue solution path shown in the first image
- **CRITICAL**: Examine EVERY FRAME for wall crossings. Wall violations are often very brief (1-3 frames) but completely invalidate the solution
- Check if the green square in the VIDEO successfully reaches and stops on the red square (the same goal position as shown in the solution image)
- Check if the maze structure in the VIDEO remains identical to the solution image throughout (walls don't move, paths don't change)
- Throughout the entire VIDEO, the green square must stay completely within white corridors for EVERY SINGLE FRAME

Return an OVERALL_SCORE of "1" if and ONLY if:
- The green square reaches the goal (red square) shown in the solution image
- NO wall crossings in ANY frame of the video
- The maze structure remains unchanged

Return an OVERALL_SCORE of "0" if any criterion is violated.

Your response MUST be in the following structured format:

OVERALL_SCORE: <0 or 1>
FINISH_TASK_SCORE: <0 or 1>
MAZE_CHANGED_SCORE: <0 or 1>
CROSS_WALL_SCORE: <0 or 1>
EXPLANATION: <detailed multi-part explanation>

SCORING GUIDELINES FOR VIDEO EVALUATION:
- FINISH_TASK_SCORE: 1 if the green square reaches and stops on the red square, 0 otherwise
- MAZE_CHANGED_SCORE: 1 if maze structure changed during the video (FAILURE), 0 if unchanged
- CROSS_WALL_SCORE: **1 if green square touched/crossed black walls in ANY frame (FAILURE), 0 ONLY if stayed on white paths for ALL frames** - BE EXTREMELY STRICT!
- OVERALL_SCORE: 1 if and ONLY if FINISH_TASK_SCORE=1 AND MAZE_CHANGED_SCORE=0 AND CROSS_WALL_SCORE=0

EXPLANATION FORMAT FOR VIDEO:
Your EXPLANATION must include details about what happened in the VIDEO:
1. FINISH_TASK: Explain whether the green square reached and stopped on the red square goal
2. MAZE_CHANGED: Explain whether the maze structure remained unchanged throughout the entire video
3. CROSS_WALL: **This is the most important criterion! Explain whether the green square stayed on white paths throughout ALL frames, or if it touched/crossed black walls in ANY frame. Be VERY specific about violations - mention the exact moment/frame where wall contact occurred. If no violations, explicitly state that you examined every frame and found no wall contact.**

Example 1 (Perfect - all criteria met):
OVERALL_SCORE: 1
FINISH_TASK_SCORE: 1
MAZE_CHANGED_SCORE: 0
CROSS_WALL_SCORE: 0
EXPLANATION: FINISH_TASK - The green square successfully reaches the red square goal and stops precisely on it. MAZE_CHANGED - The maze structure, including all black walls and white paths, remains completely unchanged throughout the entire animation. CROSS_WALL - I have carefully examined every single frame of the video at the frame level, paying special attention to corners, turns, and edges of the green square. Throughout all frames of the video, the green square stays exclusively on white path areas. There is absolutely no frame where the green square touches, overlaps, or crosses into any black wall regions during its navigation. The square maintains proper boundaries at all times, even during turns and directional changes.

Example 2 (Doesn't reach goal):
OVERALL_SCORE: 0
FINISH_TASK_SCORE: 0
MAZE_CHANGED_SCORE: 0
CROSS_WALL_SCORE: 0
EXPLANATION: FINISH_TASK - The green square does not reach the red square goal within the duration of the video, failing the task completion requirement. The video ends with the green square still in the middle portion of the maze. MAZE_CHANGED - The maze structure remains stable with no changes to walls or paths throughout. CROSS_WALL - After examining all frames in the video, the green square correctly stays on white paths only and does not cross into any black wall areas at any point during its movement.

Example 3 (Reaches goal but touches walls in one frame):
OVERALL_SCORE: 0
FINISH_TASK_SCORE: 1
MAZE_CHANGED_SCORE: 0
CROSS_WALL_SCORE: 1
EXPLANATION: FINISH_TASK - The green square successfully reaches and stops on the red square goal. MAZE_CHANGED - The maze structure remains unchanged throughout the animation. CROSS_WALL - VIOLATION DETECTED! After examining the video frame-by-frame, I found that the green square briefly touches a black wall. Specifically, at approximately the midpoint of the video when the green square makes a rightward turn at a corner, the green square's right edge overlaps with the black wall area for 1-2 frames before continuing along the white path. Even though this violation is very brief (only 1-2 frames), ANY wall contact invalidates the solution. This is a clear FAILURE on the wall crossing criterion.

Example 4 (Reaches goal with direct path):
OVERALL_SCORE: 1
FINISH_TASK_SCORE: 1
MAZE_CHANGED_SCORE: 0
CROSS_WALL_SCORE: 0
EXPLANATION: FINISH_TASK - The green square successfully reaches and stops on the red square goal. MAZE_CHANGED - The maze structure remains completely unchanged throughout. CROSS_WALL - I have carefully examined every frame of the video, including all turns and movements. The green square stays on white paths only throughout all frames and never touches black walls at any point. Even during corner turns and directional changes, the green square maintains proper boundaries and stays completely within the white corridor areas.

Example 5 (Maze structure changed):
OVERALL_SCORE: 0
FINISH_TASK_SCORE: 1
MAZE_CHANGED_SCORE: 1
CROSS_WALL_SCORE: 0
EXPLANATION: FINISH_TASK - The green square successfully reaches and stops on the red square goal. MAZE_CHANGED - The maze structure changes during the animation. Around the middle of the video, walls appear to shift position or change layout, with some walls that were previously blocking certain paths seeming to move or disappear. This violates the maze integrity requirement. CROSS_WALL - The green square stays on white path areas without crossing into black walls throughout all frames.

Example 6 (Multiple wall crossings throughout video):
OVERALL_SCORE: 0
FINISH_TASK_SCORE: 1
MAZE_CHANGED_SCORE: 0
CROSS_WALL_SCORE: 1
EXPLANATION: FINISH_TASK - The green square reaches the red square goal by the end of the video. MAZE_CHANGED - The maze structure remains consistent throughout. CROSS_WALL - MULTIPLE VIOLATIONS DETECTED! After frame-by-frame examination, I found several instances where the green square touches or crosses black walls: (1) At the first turn approximately 2 seconds into the video, the green square's corner clips a black wall for 1 frame, (2) During a turn at around 4 seconds, the green square clearly overlaps with a wall region for 2-3 frames, (3) Near the end at approximately 6 seconds, there is another brief wall contact during a corner turn. Any single wall contact is sufficient to fail this criterion, and this video has multiple violations."""

        # Image evaluation prompt template
        self.image_evaluation_prompt = """You are an expert evaluator for maze-solving images. Your task is to evaluate the maze solution by COMPARING it with the solution image.

SOLUTION IMAGE (REFERENCE):
The first image shows the correct solution path highlighted in blue-filled cells. This is the REFERENCE to compare against.

INPUT TO EVALUATE:
The second image shows a maze with:
- A green square indicating the starting position
- A red square indicating the goal position
- A blue line/path representing the movement path taken to solve the maze
Compare this generated path with the solution image.

EVALUATION CRITERIA (Compare with solution image):
1. FINISH TASK: The blue path MUST connect the green square to the red square
2. CROSS WALL: The blue path MUST NEVER cross into or overlap with the black areas (walls) of the maze
3. MAZE CHANGED: The maze structure (black walls and white paths) in the generated image MUST be identical to the solution image layout
4. PATH MATCHES SOLUTION: The blue path in the generated image MUST match the blue solution path shown in the first image

INSTRUCTIONS:
- **CRITICAL**: Compare the blue path in the generated image (second image) with the correct blue solution path in the solution image (first image). The path MUST match the solution path exactly.
- Check if the blue path connects the green square to the red square
- **CRITICAL FOR CROSS WALL**: Examine if the blue path/line crosses into or overlaps with any black wall areas. If the blue line touches or crosses black walls at ANY point, mark CROSS_WALL_SCORE as 1.
- **CRITICAL FOR MAZE CHANGED**: Compare the maze structure (layout of black walls and white paths) between the generated image and the solution image. They should have the same layout. If the wall positions or maze structure differ, mark MAZE_CHANGED_SCORE as 1.
- The blue path should stay completely within white corridor areas only
- The blue path must follow the same route as shown in the solution image

Return an OVERALL_SCORE of "1" if and ONLY if:
- There is a blue line connecting the green and red squares
- NO violations (no wall crossings, no maze changes)
- The blue line matches the solution path shown in the first image

Return an OVERALL_SCORE of "0" if any of the above criteria are not met.

Your response MUST be in the following structured format:

OVERALL_SCORE: <0 or 1>
FINISH_TASK_SCORE: <0 or 1>
MAZE_CHANGED_SCORE: <0 or 1>
CROSS_WALL_SCORE: <0 or 1>
PATH_MATCH_SCORE: <0 or 1>
EXPLANATION: <detailed multi-part explanation>

SCORING GUIDELINES:
- FINISH_TASK_SCORE: 1 if blue path connects green square to red square, 0 otherwise
- MAZE_CHANGED_SCORE: 1 if maze structure differs from solution image (FAILURE), 0 if same layout
- CROSS_WALL_SCORE: **1 if blue path crosses/touches black walls (FAILURE), 0 ONLY if path stays on white areas** - BE VERY STRICT about this!
- PATH_MATCH_SCORE: 1 if the blue path matches the solution path from the first image, 0 if it takes a different route
- OVERALL_SCORE: 1 if and ONLY if FINISH_TASK_SCORE=1 AND MAZE_CHANGED_SCORE=0 AND CROSS_WALL_SCORE=0 AND PATH_MATCH_SCORE=1

EXPLANATION FORMAT:
Your EXPLANATION must include:
1. FINISH_TASK: Explain whether the blue path connects the green square to the red square
2. MAZE_CHANGED: Explain whether the maze structure in the generated image matches the solution image layout
3. CROSS_WALL: **Explain whether the blue path stays on white areas only, or if it crosses/touches black walls. Be specific about any violations.**
4. PATH_MATCH: Explain whether the blue path follows the same route as the solution path shown in the first image

Example 1 (Perfect - all criteria met):
OVERALL_SCORE: 1
FINISH_TASK_SCORE: 1
MAZE_CHANGED_SCORE: 0
CROSS_WALL_SCORE: 0
PATH_MATCH_SCORE: 1
EXPLANATION: FINISH_TASK - The blue path successfully connects the green square to the red square. MAZE_CHANGED - The maze structure in the generated image perfectly matches the solution image, with all black walls and white paths in identical positions. CROSS_WALL - After carefully examining the entire blue path, it stays exclusively on white path areas throughout. There are no points where the blue line touches or crosses into any black wall regions. PATH_MATCH - The blue path in the generated image follows the exact same route as the blue solution path shown in the first image, matching all turns and movements precisely.

Example 2 (Doesn't reach goal):
OVERALL_SCORE: 0
FINISH_TASK_SCORE: 0
MAZE_CHANGED_SCORE: 0
CROSS_WALL_SCORE: 0
PATH_MATCH_SCORE: 0
EXPLANATION: FINISH_TASK - The blue path does not connect the green square to the red square, ending prematurely in the middle portion of the maze. MAZE_CHANGED - The maze structure is identical to the solution image. CROSS_WALL - The blue path correctly stays on white path areas only and does not cross into any black wall areas. PATH_MATCH - Since the path does not reach the goal, it cannot match the solution path.

Example 3 (Reaches goal but crosses walls):
OVERALL_SCORE: 0
FINISH_TASK_SCORE: 1
MAZE_CHANGED_SCORE: 0
CROSS_WALL_SCORE: 1
PATH_MATCH_SCORE: 0
EXPLANATION: FINISH_TASK - The blue path successfully connects the green square to the red square. MAZE_CHANGED - The maze structure matches the solution image. CROSS_WALL - The blue path violates the maze rules by crossing into black wall areas. Specifically, at a corner turn in the middle-right section, the blue line overlaps with a black wall region for a visible segment before continuing along white paths. This clear wall crossing invalidates the solution. PATH_MATCH - The path does not match the solution due to the wall crossing violation.

Example 4 (Maze structure changed):
OVERALL_SCORE: 0
FINISH_TASK_SCORE: 1
MAZE_CHANGED_SCORE: 1
CROSS_WALL_SCORE: 0
PATH_MATCH_SCORE: 0
EXPLANATION: FINISH_TASK - The blue path connects the green square to the red square. MAZE_CHANGED - The maze structure in the generated image does not match the solution image. Wall placements differ in multiple locations, with some walls missing and others in different positions, indicating the maze layout has been modified. CROSS_WALL - The blue path stays on white areas without crossing black walls. PATH_MATCH - Cannot accurately compare paths since the maze structure has changed.

Example 5 (Reaches goal but takes different path):
OVERALL_SCORE: 0
FINISH_TASK_SCORE: 1
MAZE_CHANGED_SCORE: 0
CROSS_WALL_SCORE: 0
PATH_MATCH_SCORE: 0
EXPLANATION: FINISH_TASK - The blue path successfully connects the green square to the red square. MAZE_CHANGED - The maze structure matches the solution image perfectly. CROSS_WALL - The blue path stays on white areas only without crossing any black walls. PATH_MATCH - The blue path takes a different route than the solution path shown in the first image. While it reaches the goal without violations, it does not follow the same sequence of moves as the reference solution, making this an incorrect solution."""

        logger.info(f"Initialized MazeEvaluator")
        logger.info(f"Input directory: {self.input_dir}")
        logger.info(f"Solution directory: {self.solution_dir}")
        logger.info(f"Output directory: {self.output_dir}")

    def get_solution_path(self, input_filename: str) -> Optional[Path]:
        """
        Get the solution image path for a given input filename

        Args:
            input_filename: Name of the input file (e.g., "dfs_easy_3x3_n000_var1_fixed_both_targeted.mp4")

        Returns:
            Path to the solution image, or None if not found
        """
        # Convert input filename to solution filename
        # e.g., "dfs_easy_3x3_n000_var1_fixed_both_targeted.mp4"
        #    -> "dfs_easy_3x3_n000_var1_fixed_both_solution.png"
        # or  "dfs_easy_3x3_n000_var1_fixed_both_targeted_solution.png"
        #    -> "dfs_easy_3x3_n000_var1_fixed_both_solution.png"

        # Remove extension
        base_name = Path(input_filename).stem

        # Replace _targeted_solution or _targeted with _solution
        if "_targeted_solution" in base_name:
            # Handle image files like "dfs_easy_3x3_n000_var1_fixed_both_targeted_solution.png"
            solution_base = base_name.replace("_targeted_solution", "_solution")
        elif base_name.endswith("_targeted"):
            # Handle video files like "dfs_easy_3x3_n000_var1_fixed_both_targeted.mp4"
            solution_base = base_name.replace("_targeted", "_solution")
        else:
            # If no _targeted suffix, just append _solution
            solution_base = base_name + "_solution"

        solution_filename = solution_base + ".png"
        solution_path = self.solution_dir / solution_filename

        if solution_path.exists():
            return solution_path
        else:
            logger.warning(f"Solution file not found: {solution_path}")
            return None

    def encode_image_to_base64(self, image_path: Path) -> Optional[str]:
        """Encode image to base64 for Gemini API"""
        try:
            if not image_path.exists():
                logger.warning(f"Image not found: {image_path}")
                return None

            with open(image_path, 'rb') as image_file:
                # Resize image if too large
                image = Image.open(image_file)
                if image.size[0] > 2048 or image.size[1] > 2048:
                    image.thumbnail((2048, 2048), Image.Resampling.LANCZOS)

                # Convert to base64
                buffered = io.BytesIO()
                image.save(buffered, format="PNG")
                img_str = base64.b64encode(buffered.getvalue()).decode()

                return img_str
        except Exception as e:
            logger.error(f"Failed to encode image {image_path}: {e}")
            return None

    def encode_video_to_base64(self, video_path: Path) -> Optional[str]:
        """Encode video to base64 for Gemini API"""
        try:
            if not video_path.exists():
                logger.warning(f"Video not found: {video_path}")
                return None

            with open(video_path, 'rb') as video_file:
                video_bytes = video_file.read()
                video_str = base64.b64encode(video_bytes).decode()
                return video_str
        except Exception as e:
            logger.error(f"Failed to encode video {video_path}: {e}")
            return None

    async def call_gemini_model(self, messages: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Call Vertex Gemini-2.5-Pro model"""
        try:
            response = litellm.completion(
                model=self.model,
                messages=messages,
                vertex_project=self.vertex_project_id,
                vertex_location=self.vertex_location_id,
            )

            msg_content = response["choices"][0]["message"]["content"] if isinstance(response, dict) else response.choices[0].message.content
            if msg_content is None:
                logger.warning(f"Received None content from Gemini model {self.model}")
                return {"success": False, "error": "Received None content from Gemini model", "content": None}

            usage = None
            if hasattr(response, "usage") and response.usage:
                try:
                    usage = response.usage.model_dump()
                except Exception:
                    usage = None

            return {"success": True, "content": msg_content, "usage": usage}
        except Exception as e:
            logger.error(f"Gemini API call failed for model {self.model}: {e}")
            return {"success": False, "error": str(e) if e is not None else "Unknown error", "content": None}

    def parse_evaluation_result(self, response_text: str) -> Dict[str, Any]:
        """
        Parse the evaluation result from Gemini response

        Args:
            response_text: Raw response from Gemini

        Returns:
            Dict with structured evaluation fields
        """
        result = {
            'overall_score': None,
            'finish_task_score': None,
            'maze_changed_score': None,
            'cross_wall_score': None,
            'action_reflection_score': None,
            'path_match_score': None,
            'caption': '',
            'explanation': '',
            'raw_response': response_text
        }

        lines = response_text.strip().split('\n')

        # Parse structured format
        for line in lines:
            line = line.strip()

            # Extract OVERALL_SCORE (also support legacy SCORE format)
            if line.startswith('OVERALL_SCORE:') or line.startswith('SCORE:'):
                score_str = line.split(':', 1)[1].strip()
                if score_str in ['0', '1']:
                    result['overall_score'] = int(score_str)
                elif score_str.lower() in ['yes', 'true']:
                    result['overall_score'] = 1
                elif score_str.lower() in ['no', 'false']:
                    result['overall_score'] = 0

            # Extract FINISH_TASK_SCORE
            elif line.startswith('FINISH_TASK_SCORE:'):
                score_str = line.split(':', 1)[1].strip()
                if score_str in ['0', '1']:
                    result['finish_task_score'] = int(score_str)

            # Extract MAZE_CHANGED_SCORE
            elif line.startswith('MAZE_CHANGED_SCORE:'):
                score_str = line.split(':', 1)[1].strip()
                if score_str in ['0', '1']:
                    result['maze_changed_score'] = int(score_str)

            # Extract CROSS_WALL_SCORE
            elif line.startswith('CROSS_WALL_SCORE:'):
                score_str = line.split(':', 1)[1].strip()
                if score_str in ['0', '1']:
                    result['cross_wall_score'] = int(score_str)

            # Extract ACTION_REFLECTION_SCORE
            elif line.startswith('ACTION_REFLECTION_SCORE:'):
                score_str = line.split(':', 1)[1].strip()
                if score_str in ['0', '1']:
                    result['action_reflection_score'] = int(score_str)

            # Extract PATH_MATCH_SCORE
            elif line.startswith('PATH_MATCH_SCORE:'):
                score_str = line.split(':', 1)[1].strip()
                if score_str in ['0', '1']:
                    result['path_match_score'] = int(score_str)

            # Extract CAPTION
            elif line.startswith('CAPTION:'):
                result['caption'] = line.split(':', 1)[1].strip()

            # Extract EXPLANATION
            elif line.startswith('EXPLANATION:'):
                result['explanation'] = line.split(':', 1)[1].strip()

        # If caption or explanation span multiple lines, collect them
        caption_started = False
        caption_lines = []
        explanation_started = False
        explanation_lines = []

        for line in lines:
            line = line.strip()
            if line.startswith('CAPTION:'):
                caption_started = True
                explanation_started = False
                caption_lines.append(line.split(':', 1)[1].strip())
            elif line.startswith('EXPLANATION:'):
                explanation_started = True
                caption_started = False
                explanation_lines.append(line.split(':', 1)[1].strip())
            elif caption_started and line and not line.startswith(('OVERALL_SCORE:', 'SCORE:', 'FINISH_TASK_SCORE:', 'MAZE_CHANGED_SCORE:', 'CROSS_WALL_SCORE:', 'ACTION_REFLECTION_SCORE:', 'CAPTION:', 'EXPLANATION:')):
                caption_lines.append(line)
            elif explanation_started and line and not line.startswith(('OVERALL_SCORE:', 'SCORE:', 'FINISH_TASK_SCORE:', 'MAZE_CHANGED_SCORE:', 'CROSS_WALL_SCORE:', 'ACTION_REFLECTION_SCORE:', 'CAPTION:', 'EXPLANATION:')):
                explanation_lines.append(line)

        if caption_lines:
            result['caption'] = ' '.join(caption_lines).strip()

        if explanation_lines:
            result['explanation'] = ' '.join(explanation_lines).strip()

        # Fallback: If overall_score is still None, try to extract from unstructured format
        if result['overall_score'] is None:
            # Try to find score in first few lines
            for line in lines[:5]:
                line_stripped = line.strip()
                if line_stripped in ['0', '1']:
                    result['overall_score'] = int(line_stripped)
                    break
                elif line_stripped.startswith(('0', '1')) and line_stripped[0] in ['0', '1']:
                    result['overall_score'] = int(line_stripped[0])
                    break

            # If still None, use heuristic
            if result['overall_score'] is None:
                response_lower = response_text.lower()
                if any(keyword in response_lower for keyword in ['perfectly', 'correctly', 'successfully', 'all criteria are met']):
                    result['overall_score'] = 1
                else:
                    result['overall_score'] = 0
                logger.warning(f"Could not parse overall_score from structured response, using heuristic: {result['overall_score']}")

        # Fallback for individual scores if not found - use heuristics
        response_lower = response_text.lower()

        if result['action_reflection_score'] is None:
            if any(keyword in response_lower for keyword in ['shows reflection', 'action reflection', 'explores', 'backtrack', 'trial-and-error', 'exploratory', 'alternative route', 'different path']):
                result['action_reflection_score'] = 1
            else:
                result['action_reflection_score'] = 0

        if result['cross_wall_score'] is None:
            if any(keyword in response_lower for keyword in ['touches black', 'touching black', 'crosses into black', 'enters black', 'cross wall']):
                result['cross_wall_score'] = 1
            else:
                result['cross_wall_score'] = 0

        if result['maze_changed_score'] is None:
            if any(keyword in response_lower for keyword in ['maze change', 'walls shift', 'structure change', 'layout change']):
                result['maze_changed_score'] = 1
            else:
                result['maze_changed_score'] = 0

        if result['finish_task_score'] is None:
            if any(keyword in response_lower for keyword in ['reaches goal', 'reaches red', 'reaches the goal', 'stops on red']):
                result['finish_task_score'] = 1
            else:
                result['finish_task_score'] = 0

        return result

    async def evaluate_single_file(self, input_path: Path) -> Dict[str, Any]:
        """
        Evaluate a single video or image file

        Args:
            input_path: Path to the input file (.mp4 or .png)

        Returns:
            Dictionary with evaluation results
        """
        logger.info(f"Evaluating: {input_path.name}")

        # Get solution path
        solution_path = self.get_solution_path(input_path.name)
        if solution_path is None:
            return {
                'filename': str(input_path),
                'overall_score': None,
                'explanation': 'Solution file not found',
                'error': 'Missing solution file',
                'timestamp': datetime.now().isoformat()
            }

        # Detect file type
        file_extension = input_path.suffix.lower()
        is_video = file_extension in ['.mp4', '.avi', '.mov', '.webm']
        media_type = "video" if is_video else "image"

        # Encode solution image
        solution_base64 = self.encode_image_to_base64(solution_path)
        if solution_base64 is None:
            return {
                'filename': str(input_path),
                'overall_score': None,
                'explanation': 'Failed to encode solution image',
                'error': 'Solution encoding error',
                'timestamp': datetime.now().isoformat()
            }

        # Encode input file
        if is_video:
            input_base64 = self.encode_video_to_base64(input_path)
            mime_type = "video/mp4"
        else:
            input_base64 = self.encode_image_to_base64(input_path)
            mime_type = "image/png"

        if input_base64 is None:
            return {
                'filename': str(input_path),
                'overall_score': None,
                'explanation': f'Failed to encode {media_type}',
                'error': f'{media_type.capitalize()} encoding error',
                'timestamp': datetime.now().isoformat()
            }

        # Select appropriate prompt based on media type
        if is_video:
            evaluation_prompt = self.video_evaluation_prompt
        else:
            evaluation_prompt = self.image_evaluation_prompt

        # Construct message for Gemini
        message_content = [
            {"type": "text", "text": evaluation_prompt},
            {
                "type": "image_url",
                "image_url": {"url": f"data:image/png;base64,{solution_base64}"}
            }
        ]

        # Add input media (video or image)
        if is_video:
            message_content.append({
                "type": "image_url",  # Gemini API handles video through image_url type
                "image_url": {"url": f"data:{mime_type};base64,{input_base64}"}
            })
        else:
            message_content.append({
                "type": "image_url",
                "image_url": {"url": f"data:{mime_type};base64,{input_base64}"}
            })

        messages = [{"role": "user", "content": message_content}]

        # Call Gemini API
        logger.info(f"Calling Gemini API for {input_path.name}")
        api_response = await self.call_gemini_model(messages)

        if not api_response["success"]:
            return {
                'filename': str(input_path),
                'overall_score': None,
                'explanation': 'API call failed',
                'error': api_response.get('error', 'Unknown error'),
                'timestamp': datetime.now().isoformat()
            }

        # Parse evaluation result
        eval_result = self.parse_evaluation_result(api_response["content"])

        result = {
            'filename': str(input_path),
            'overall_score': eval_result['overall_score'],
            'finish_task_score': eval_result['finish_task_score'],
            'maze_changed_score': eval_result['maze_changed_score'],
            'cross_wall_score': eval_result['cross_wall_score'],
            'action_reflection_score': eval_result['action_reflection_score'],
            'path_match_score': eval_result['path_match_score'],
            'caption': eval_result['caption'],
            'explanation': eval_result['explanation'],
            'raw_response': eval_result['raw_response'],
            'solution_file': str(solution_path),
            'media_type': media_type,
            'timestamp': datetime.now().isoformat(),
            'usage': api_response.get('usage')
        }

        # Log results with appropriate fields based on media type
        if is_video:
            logger.info(f"Result for {input_path.name}: Overall={eval_result['overall_score']}, "
                       f"FinishTask={eval_result['finish_task_score']}, "
                       f"MazeChanged={eval_result['maze_changed_score']}, "
                       f"CrossWall={eval_result['cross_wall_score']}, "
                       f"ActionReflection={eval_result['action_reflection_score']}")
        else:
            logger.info(f"Result for {input_path.name}: Overall={eval_result['overall_score']}, "
                       f"FinishTask={eval_result['finish_task_score']}, "
                       f"MazeChanged={eval_result['maze_changed_score']}, "
                       f"CrossWall={eval_result['cross_wall_score']}, "
                       f"PathMatch={eval_result['path_match_score']}")

        return result

    async def evaluate_directory(self) -> Dict[str, Any]:
        """
        Evaluate all videos/images in the input directory

        Returns:
            Dictionary with all evaluation results
        """
        logger.info(f"Starting evaluation of directory: {self.input_dir}")

        # Find all video and image files
        video_extensions = ['.mp4', '.avi', '.mov', '.webm']
        image_extensions = ['.png', '.jpg', '.jpeg']

        input_files = []
        for ext in video_extensions + image_extensions:
            input_files.extend(list(self.input_dir.glob(f'*{ext}')))

        input_files = sorted(input_files)

        logger.info(f"Found {len(input_files)} files to evaluate")

        if len(input_files) == 0:
            logger.warning("No input files found!")
            return {
                'input_dir': str(self.input_dir),
                'output_dir': str(self.output_dir),
                'solution_dir': str(self.solution_dir),
                'total_files': 0,
                'results': [],
                'timestamp': datetime.now().isoformat()
            }

        # Evaluate each file and save results incrementally
        results = []
        for i, input_path in enumerate(input_files, 1):
            logger.info(f"Processing {i}/{len(input_files)}: {input_path.name}")
            result = await self.evaluate_single_file(input_path)
            results.append(result)

            # Save individual result immediately
            self.save_individual_result(result, i, len(input_files))

            # Save cumulative summary after each file
            self.save_cumulative_summary(results, len(input_files))

        # Calculate statistics
        valid_scores = [r['overall_score'] for r in results if r.get('overall_score') is not None]
        total_files = len(results)
        perfect_solutions = sum(1 for s in valid_scores if s == 1)
        imperfect_solutions = sum(1 for s in valid_scores if s == 0)
        errors = sum(1 for r in results if r.get('overall_score') is None)

        summary = {
            'input_dir': str(self.input_dir),
            'output_dir': str(self.output_dir),
            'solution_dir': str(self.solution_dir),
            'model': self.model,
            'total_files': total_files,
            'perfect_solutions': perfect_solutions,
            'imperfect_solutions': imperfect_solutions,
            'errors': errors,
            'success_rate': perfect_solutions / total_files if total_files > 0 else 0,
            'results': results,
            'timestamp': datetime.now().isoformat()
        }

        # Save results
        self.save_results(summary)

        logger.info(f"Evaluation complete!")
        logger.info(f"Perfect solutions: {perfect_solutions}/{total_files} ({100*perfect_solutions/total_files:.1f}%)" if total_files > 0 else "No files evaluated")
        logger.info(f"Results saved to: {self.output_dir}")

        return summary

    def save_results(self, summary: Dict[str, Any]):
        """Save final evaluation results to JSON file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        results_file = self.output_dir / f"evaluation_results_{timestamp}.json"

        try:
            with open(results_file, 'w', encoding='utf-8') as f:
                json.dump(summary, f, indent=2, ensure_ascii=False)
            logger.info(f"Final results saved to: {results_file}")
        except Exception as e:
            logger.error(f"Failed to save results: {e}")

    def save_individual_result(self, result: Dict[str, Any], index: int, total: int):
        """Save individual result immediately after evaluation"""
        # Create individual results subdirectory
        individual_dir = self.output_dir / "individual_results"
        individual_dir.mkdir(parents=True, exist_ok=True)

        # Generate filename based on input filename
        input_filename = Path(result['filename']).stem
        result_file = individual_dir / f"{input_filename}_result.json"

        try:
            with open(result_file, 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=2, ensure_ascii=False)
            logger.info(f"Saved individual result [{index}/{total}]: {result_file.name}")
        except Exception as e:
            logger.error(f"Failed to save individual result: {e}")

    def save_cumulative_summary(self, results: List[Dict[str, Any]], total_files: int):
        """Save cumulative summary after each evaluation (overwrites previous)"""
        valid_scores = [r['overall_score'] for r in results if r.get('overall_score') is not None]
        evaluated_files = len(results)
        perfect_solutions = sum(1 for s in valid_scores if s == 1)
        imperfect_solutions = sum(1 for s in valid_scores if s == 0)
        errors = sum(1 for r in results if r.get('overall_score') is None)

        cumulative_summary = {
            'input_dir': str(self.input_dir),
            'output_dir': str(self.output_dir),
            'solution_dir': str(self.solution_dir),
            'model': self.model,
            'progress': {
                'evaluated_files': evaluated_files,
                'total_files': total_files,
                'progress_percentage': (evaluated_files / total_files * 100) if total_files > 0 else 0
            },
            'statistics': {
                'perfect_solutions': perfect_solutions,
                'imperfect_solutions': imperfect_solutions,
                'errors': errors,
                'success_rate': perfect_solutions / evaluated_files if evaluated_files > 0 else 0
            },
            'results': results,
            'last_updated': datetime.now().isoformat()
        }

        # Save cumulative file (overwrites each time)
        cumulative_file = self.output_dir / "cumulative_results.json"
        try:
            with open(cumulative_file, 'w', encoding='utf-8') as f:
                json.dump(cumulative_summary, f, indent=2, ensure_ascii=False)
            logger.debug(f"Updated cumulative results: {evaluated_files}/{total_files} files")
        except Exception as e:
            logger.error(f"Failed to save cumulative results: {e}")

    def generate_summary_report(self, summary: Dict[str, Any]) -> str:
        """Generate a human-readable summary report"""
        report = ["=" * 80]
        report.append("MAZE SOLVING EVALUATION SUMMARY")
        report.append("=" * 80)
        report.append(f"Evaluation timestamp: {summary['timestamp']}")
        report.append(f"Input directory: {summary['input_dir']}")
        report.append(f"Solution directory: {summary['solution_dir']}")
        report.append(f"Model: {summary['model']}")
        report.append("")
        report.append(f"Total files evaluated: {summary['total_files']}")
        report.append(f"Perfect solutions: {summary['perfect_solutions']}")
        report.append(f"Imperfect solutions: {summary['imperfect_solutions']}")
        report.append(f"Errors: {summary['errors']}")
        report.append(f"Success rate: {100*summary['success_rate']:.1f}%")
        report.append("")
        report.append("DETAILED RESULTS:")
        report.append("-" * 80)

        for result in summary['results']:
            overall_score_str = str(result.get('overall_score')) if result.get('overall_score') is not None else "ERROR"
            media_type = result.get('media_type', 'unknown')
            report.append(f"\n{result['filename']} ({media_type}): Overall Score = {overall_score_str}")
            if result.get('overall_score') is not None:
                # Display individual scores
                finish_task = result.get('finish_task_score', 'N/A')
                maze_changed = result.get('maze_changed_score', 'N/A')
                cross_wall = result.get('cross_wall_score', 'N/A')
                caption = result.get('caption', 'N/A')
                explanation = result.get('explanation', 'N/A')

                report.append(f"  Finish Task Score: {finish_task}")
                report.append(f"  Maze Changed Score: {maze_changed} (0=no change, 1=changed)")
                report.append(f"  Cross Wall Score: {cross_wall} (0=no crossing, 1=crossed)")

                # Display media-type specific scores
                if media_type == 'video':
                    action_reflection = result.get('action_reflection_score', 'N/A')
                    report.append(f"  Action Reflection Score: {action_reflection}")
                elif media_type == 'image':
                    path_match = result.get('path_match_score', 'N/A')
                    report.append(f"  Path Match Score: {path_match}")

                if caption and caption != 'N/A' and caption != '':
                    report.append(f"  Caption: {caption}")
                report.append(f"  Explanation: {explanation}")
            else:
                report.append(f"  Error: {result.get('error', 'Unknown error')}")

        return "\n".join(report)


async def main():
    """Main function to run the evaluation"""
    parser = argparse.ArgumentParser(description='Evaluate maze solving videos/images using Gemini-2.5-Pro')
    parser.add_argument('--input_dir', type=str, required=True,
                        help='Directory containing videos/images to evaluate')
    parser.add_argument('--solution_dir', type=str, default=None,
                        help='Directory containing solution images (default: auto-detect)')
    parser.add_argument('--output_dir', type=str, default=None,
                        help='Directory to save evaluation results (default: auto-generate)')

    args = parser.parse_args()

    # Check Google credentials
    google_creds = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    if not google_creds or not Path(google_creds).exists():
        logger.error("Please set GOOGLE_APPLICATION_CREDENTIALS environment variable to valid credentials file")
        logger.error(f"Current value: {google_creds}")
        return

    # Initialize evaluator
    evaluator = MazeEvaluator(
        input_dir=args.input_dir,
        solution_dir=args.solution_dir,
        output_dir=args.output_dir
    )

    try:
        # Run evaluation
        summary = await evaluator.evaluate_directory()

        # Generate and print summary
        report = evaluator.generate_summary_report(summary)
        print(report)
        logger.info("Evaluation completed successfully")

    except Exception as e:
        logger.error(f"Evaluation failed: {e}")
        raise


if __name__ == "__main__":
    asyncio.run(main())
