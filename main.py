import cv2
import numpy as np
from collections import deque

def setValues(x):
    pass

def open_canvas():
    cv2.namedWindow('Color Detectors')
    # HSV settings optimized for blue detection
    cv2.createTrackbar('Upper Hue', 'Color Detectors', 140, 180, setValues)
    cv2.createTrackbar('Upper Saturation', 'Color Detectors', 255, 255, setValues)
    cv2.createTrackbar('Upper Value', 'Color Detectors', 255, 255, setValues)
    cv2.createTrackbar('Lower Hue', 'Color Detectors', 100, 180, setValues)
    cv2.createTrackbar('Lower Saturation', 'Color Detectors', 100, 255, setValues)
    cv2.createTrackbar('Lower Value', 'Color Detectors', 100, 255, setValues)
    
    # Brush size control
    cv2.createTrackbar('Brush Size', 'Color Detectors', 2, 20, setValues)
    
    # Eraser size control
    cv2.createTrackbar('Eraser Size', 'Color Detectors', 30, 100, setValues)

    bpoints = [deque(maxlen=512)]
    gpoints = [deque(maxlen=512)]
    rpoints = [deque(maxlen=512)]
    ypoints = [deque(maxlen=512)]
    ppoints = [deque(maxlen=512)]
    
    # Store brush sizes for each color
    bbrush_sizes = [deque(maxlen=512)]
    gbrush_sizes = [deque(maxlen=512)]
    rbrush_sizes = [deque(maxlen=512)]
    ybrush_sizes = [deque(maxlen=512)]
    pbrush_sizes = [deque(maxlen=512)]

    blue_index = 0
    green_index = 0
    red_index = 0
    yellow_index = 0
    pink_index = 0

    kernel = np.ones((5, 5), np.uint8)
    colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (0, 255, 255), (128, 0, 128)]
    colorIndex = 0

    paintWindow = np.zeros((471, 636, 3)) + 255
    paintWindow = cv2.rectangle(paintWindow, (40, 1), (120, 65), (0, 0, 0), 2)
    paintWindow = cv2.rectangle(paintWindow, (140, 1), (220, 65), colors[0], -1)
    paintWindow = cv2.rectangle(paintWindow, (240, 1), (320, 65), colors[1], -1)
    paintWindow = cv2.rectangle(paintWindow, (340, 1), (420, 65), colors[2], -1)
    paintWindow = cv2.rectangle(paintWindow, (440, 1), (520, 65), colors[3], -1)
    paintWindow = cv2.rectangle(paintWindow, (540, 1), (620, 65), colors[4], -1)

    cv2.putText(paintWindow, "CLEAR", (49, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
    cv2.putText(paintWindow, "BLUE", (159, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
    cv2.putText(paintWindow, "GREEN", (250, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
    cv2.putText(paintWindow, "RED", (359, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
    cv2.putText(paintWindow, "YELLOW", (450, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
    cv2.putText(paintWindow, "Purple", (559, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)

    cap = cv2.VideoCapture(0)
    eraser_mode = False
    brush_size = 2  # Default brush size
    
    # Create eraser mask for paint window
    eraser_mask = np.zeros((471, 636), dtype=np.uint8)

    while True:
        try:
            ret, frame = cap.read()
            if not ret:
                print("Failed to read frame from camera")
                break
            frame = cv2.flip(frame, 1)
            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

            u_hue = cv2.getTrackbarPos("Upper Hue", "Color Detectors")
            u_saturation = cv2.getTrackbarPos("Upper Saturation", "Color Detectors")
            u_value = cv2.getTrackbarPos("Upper Value", "Color Detectors")
            l_hue = cv2.getTrackbarPos("Lower Hue", "Color Detectors")
            l_saturation = cv2.getTrackbarPos("Lower Saturation", "Color Detectors")
            l_value = cv2.getTrackbarPos("Lower Value", "Color Detectors")
            brush_size = cv2.getTrackbarPos("Brush Size", "Color Detectors")
            eraser_radius = cv2.getTrackbarPos("Eraser Size", "Color Detectors")
            Upper_hsv = np.array([u_hue, u_saturation, u_value])
            Lower_hsv = np.array([l_hue, l_saturation, l_value])

            frame = cv2.rectangle(frame, (40, 1), (120, 65), (0, 0, 0), 2)
            frame = cv2.rectangle(frame, (140, 1), (220, 65), colors[0], -1)
            frame = cv2.rectangle(frame, (240, 1), (320, 65), colors[1], -1)
            frame = cv2.rectangle(frame, (340, 1), (420, 65), colors[2], -1)
            frame = cv2.rectangle(frame, (440, 1), (520, 65), colors[3], -1)
            frame = cv2.rectangle(frame, (540, 1), (620, 65), colors[4], -1)

            eraser_text_color = (255, 0, 0) if eraser_mode else (0, 0, 0)
            cv2.putText(frame, "CLEAR", (49, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, eraser_text_color, 1, cv2.LINE_AA)
            cv2.putText(frame, "BLUE", (159, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
            cv2.putText(frame, "GREEN", (250, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
            cv2.putText(frame, "RED", (359, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
            cv2.putText(frame, "YELLOW", (450, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
            cv2.putText(frame, "Purple", (559, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
            
            # Display brush and eraser sizes
            mode_text = "ERASER" if eraser_mode else "DRAW"
            size_text = f"Eraser: {eraser_radius}" if eraser_mode else f"Brush: {brush_size}"
            cv2.putText(frame, f"{mode_text} - {size_text}", (10, frame.shape[0] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2, cv2.LINE_AA)

            mask = cv2.inRange(hsv, Lower_hsv, Upper_hsv)
            mask = cv2.erode(mask, kernel, iterations=1)
            mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
            mask = cv2.dilate(mask, kernel, iterations=1)

            cnts, _ = cv2.findContours(mask.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            center = None

            if len(cnts) > 0:
                cnt = sorted(cnts, key=cv2.contourArea, reverse=True)[0]
                if cv2.contourArea(cnt) > 100:  # Only process contours with sufficient area
                    (x, y), radius = cv2.minEnclosingCircle(cnt)
                    cv2.circle(frame, (int(x), int(y)), int(radius), (0, 255, 255), 2)
                    M = cv2.moments(cnt)
                    if M['m00'] != 0:
                        center = (int(M['m10'] / M['m00']), int(M['m01'] / M['m00']))
                    else:
                        center = (int(x), int(y))  # Fallback to circle center if moments fail
                else:
                    center = None

                if center is not None:
                    if center[1] <= 65:
                        if 40 <= center[0] <= 140:
                            eraser_mode = True
                        elif 140 <= center[0] <= 220:
                            colorIndex = 0
                            eraser_mode = False
                            eraser_mask.fill(0)  # Clear eraser mask when switching modes
                        elif 240 <= center[0] <= 320:
                            colorIndex = 1
                            eraser_mode = False
                            eraser_mask.fill(0)  # Clear eraser mask when switching modes
                        elif 340 <= center[0] <= 420:
                            colorIndex = 2
                            eraser_mode = False
                            eraser_mask.fill(0)  # Clear eraser mask when switching modes
                        elif 440 <= center[0] <= 520:
                            colorIndex = 3
                            eraser_mode = False
                            eraser_mask.fill(0)  # Clear eraser mask when switching modes
                        elif 540 <= center[0] <= 620:
                            colorIndex = 4
                            eraser_mode = False
                            eraser_mask.fill(0)  # Clear eraser mask when switching modes
                    else:
                        if eraser_mode:
                            try:
                                # Update eraser mask for paint window (only in drawing area, not color chart)
                                if center[1] > 65:  # Only erase below the color chart
                                    cv2.circle(eraser_mask, center, eraser_radius, 255, -1)
                                
                                # Erase by removing points near the cursor - improved approach
                                eraser_squared = eraser_radius * eraser_radius  # Avoid sqrt calculation
                                points_lists = [bpoints, gpoints, rpoints, ypoints, ppoints]
                                brush_lists = [bbrush_sizes, gbrush_sizes, rbrush_sizes, ybrush_sizes, pbrush_sizes]
                                
                                for i, points_list in enumerate(points_lists):
                                    for j, points in enumerate(points_list):
                                        # Create new deques without points within eraser radius
                                        new_points = deque(maxlen=512)
                                        new_brush_sizes = deque(maxlen=512)
                                        
                                        for k, point in enumerate(points):
                                            if point is not None:
                                                dist_squared = ((point[0] - center[0])**2 + (point[1] - center[1])**2)
                                                if dist_squared >= eraser_squared:
                                                    new_points.append(point)
                                                    # Also keep the corresponding brush size
                                                    if k < len(brush_lists[i][j]):
                                                        new_brush_sizes.append(brush_lists[i][j][k])
                                        
                                        # Replace the old deques with the new ones
                                        points.clear()
                                        points.extend(new_points)
                                        brush_lists[i][j].clear()
                                        brush_lists[i][j].extend(new_brush_sizes)
                            except Exception as e:
                                print(f"Error in eraser logic: {e}")
                                pass
                        else:
                            if colorIndex == 0:
                                bpoints[blue_index].appendleft(center)
                                bbrush_sizes[blue_index].appendleft(brush_size)
                            elif colorIndex == 1:
                                gpoints[green_index].appendleft(center)
                                gbrush_sizes[green_index].appendleft(brush_size)
                            elif colorIndex == 2:
                                rpoints[red_index].appendleft(center)
                                rbrush_sizes[red_index].appendleft(brush_size)
                            elif colorIndex == 3:
                                ypoints[yellow_index].appendleft(center)
                                ybrush_sizes[yellow_index].appendleft(brush_size)
                            elif colorIndex == 4:
                                ppoints[pink_index].appendleft(center)
                                pbrush_sizes[pink_index].appendleft(brush_size)

            else:
                bpoints.append(deque(maxlen=512))
                bbrush_sizes.append(deque(maxlen=512))
                blue_index += 1
                gpoints.append(deque(maxlen=512))
                gbrush_sizes.append(deque(maxlen=512))
                green_index += 1
                rpoints.append(deque(maxlen=512))
                rbrush_sizes.append(deque(maxlen=512))
                red_index += 1
                ypoints.append(deque(maxlen=512))
                ybrush_sizes.append(deque(maxlen=512))
                yellow_index += 1
                ppoints.append(deque(maxlen=512))
                pbrush_sizes.append(deque(maxlen=512))
                pink_index += 1

            points = [bpoints, gpoints, rpoints, ypoints, ppoints]
            brush_sizes = [bbrush_sizes, gbrush_sizes, rbrush_sizes, ybrush_sizes, pbrush_sizes]
            for i in range(len(points)):
                for j in range(len(points[i])):
                    for k in range(1, len(points[i][j])):
                        if points[i][j][k - 1] is None or points[i][j][k] is None:
                            continue
                        # Use the brush size that was stored when the point was drawn
                        stored_brush_size = brush_sizes[i][j][k] if k < len(brush_sizes[i][j]) else brush_size
                        cv2.line(frame, points[i][j][k - 1], points[i][j][k], colors[i], stored_brush_size)
                        cv2.line(paintWindow, points[i][j][k - 1], points[i][j][k], colors[i], stored_brush_size)
        
            # Apply eraser mask to paint window, but preserve color chart
            if eraser_mode:
                # Create a copy of the eraser mask
                temp_mask = eraser_mask.copy()
                # Set the color chart area (top 65 pixels) to 0 in the mask
                temp_mask[0:65, :] = 0
                # Apply erasing only to the drawing area
                paintWindow[temp_mask > 0] = 255
                
                # Always redraw the color chart to ensure it's visible
                paintWindow = cv2.rectangle(paintWindow, (40, 1), (120, 65), (0, 0, 0), 2)
                paintWindow = cv2.rectangle(paintWindow, (140, 1), (220, 65), colors[0], -1)
                paintWindow = cv2.rectangle(paintWindow, (240, 1), (320, 65), colors[1], -1)
                paintWindow = cv2.rectangle(paintWindow, (340, 1), (420, 65), colors[2], -1)
                paintWindow = cv2.rectangle(paintWindow, (440, 1), (520, 65), colors[3], -1)
                paintWindow = cv2.rectangle(paintWindow, (540, 1), (620, 65), colors[4], -1)
                
                cv2.putText(paintWindow, "CLEAR", (49, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
                cv2.putText(paintWindow, "BLUE", (159, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
                cv2.putText(paintWindow, "GREEN", (250, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
                cv2.putText(paintWindow, "RED", (359, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
                cv2.putText(paintWindow, "YELLOW", (450, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
                cv2.putText(paintWindow, "Purple", (559, 33), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
            
            # Display brush and eraser sizes on paint window
            mode_text = "ERASER" if eraser_mode else "DRAW"
            size_text = f"Eraser Size: {eraser_radius}" if eraser_mode else f"Brush Size: {brush_size}"
            cv2.putText(paintWindow, f"{mode_text} - {size_text}", (10, paintWindow.shape[0] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2, cv2.LINE_AA)

            cv2.imshow("Paint", paintWindow)
            cv2.imshow("Tracking", frame)

            k = cv2.waitKey(1) & 0xFF
            if k == 27:
                break
        except Exception as e:
            print(f"Error in main loop: {e}")
            break

    cap.release()
    cv2.destroyAllWindows()

open_canvas()