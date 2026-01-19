// Learning Objective: This tutorial will teach you how to programmatically
// generate and visualize the Mandelbrot set using Java. We'll focus on
// understanding the core mathematical concept behind the Mandelbrot set
// and how to translate that into code.

// Import necessary libraries for image manipulation.
import java.awt.image.BufferedImage;
import java.awt.Color;
import java.io.File;
import java.io.IOException;
import javax.imageio.ImageIO;

public class MandelbrotGenerator {

    // The main method where our program execution begins.
    public static void main(String[] args) {
        // Define the dimensions of the image we want to generate.
        // A larger image takes more time to compute.
        int width = 800;
        int height = 600;

        // Create a BufferedImage object. This is where we'll "draw" our fractal.
        // BufferedImage.TYPE_INT_RGB is a common format for color images.
        BufferedImage mandelbrotImage = new BufferedImage(width, height, BufferedImage.TYPE_INT_RGB);

        // Define the region of the complex plane we want to explore.
        // The Mandelbrot set is typically viewed in the range [-2, 1] for the real axis
        // and [-1.5, 1.5] for the imaginary axis.
        double realMin = -2.0;
        double realMax = 1.0;
        double imagMin = -1.5;
        double imagMax = 1.5;

        // Define the maximum number of iterations. This is crucial for determining
        // whether a point is "inside" or "outside" the Mandelbrot set.
        // A higher value means more detail but also slower computation.
        int maxIterations = 1000;

        // Loop through each pixel of our image.
        // Each pixel will correspond to a point in the complex plane.
        for (int x = 0; x < width; x++) {
            for (int y = 0; y < height; y++) {

                // Map the pixel coordinates (x, y) to a complex number (cRe, cIm).
                // This is done by scaling the pixel coordinates to the chosen range
                // of the complex plane.
                double cRe = realMin + (x / (double) width) * (realMax - realMin);
                double cIm = imagMin + (y / (double) height) * (imagMax - imagMin);

                // Now, we perform the core Mandelbrot calculation for this complex number 'c'.
                // We start with z = 0.
                double zRe = 0.0;
                double zIm = 0.0;
                int iterations = 0;

                // The Mandelbrot set is defined by the condition that the sequence
                // z_n+1 = z_n^2 + c does not diverge to infinity.
                // We iterate this formula a certain number of times (maxIterations).
                // If the magnitude of 'z' (sqrt(zRe^2 + zIm^2)) exceeds 2, we assume
                // it will diverge.
                while (zRe * zRe + zIm * zIm < 4.0 && iterations < maxIterations) {
                    // Calculate z^2:
                    // (a + bi)^2 = a^2 - b^2 + 2abi
                    double zReSquared = zRe * zRe - zIm * zIm;
                    double zImSquared = 2.0 * zRe * zIm;

                    // Update z: z = z^2 + c
                    zRe = zReSquared + cRe;
                    zIm = zImSquared + cIm;

                    // Increment the iteration count.
                    iterations++;
                }

                // Determine the color of the pixel based on the number of iterations.
                // If iterations == maxIterations, the point is likely in the Mandelbrot set.
                // Otherwise, the point is outside. We use the iteration count to color
                // the points outside the set, creating the characteristic fractal patterns.
                Color pixelColor;
                if (iterations == maxIterations) {
                    // Points inside the set are typically colored black.
                    pixelColor = Color.BLACK;
                } else {
                    // Points outside the set are colored based on how quickly they escaped.
                    // We can create different color schemes by changing this logic.
                    // A simple gradient based on iterations.
                    float hue = (float) iterations / maxIterations;
                    float saturation = 1.0f;
                    float brightness = 1.0f;
                    pixelColor = Color.getHSBColor(hue, saturation, brightness);
                }

                // Set the color of the current pixel in our image.
                mandelbrotImage.setRGB(x, y, pixelColor.getRGB());
            }
        }

        // --- Example Usage: Saving the generated image ---
        try {
            File outputfile = new File("mandelbrot.png");
            // ImageIO.write is a convenient way to save images in various formats.
            ImageIO.write(mandelbrotImage, "png", outputfile);
            System.out.println("Mandelbrot image generated successfully: mandelbrot.png");
        } catch (IOException e) {
            System.err.println("Error saving Mandelbrot image: " + e.getMessage());
        }
    }
}