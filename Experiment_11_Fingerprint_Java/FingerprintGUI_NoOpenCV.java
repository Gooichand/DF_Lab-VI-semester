// FingerprintGUI_NoOpenCV.java
// Standalone version — NO OpenCV required.
// Simulates fingerprint matching using pixel-level comparison of loaded images.

import javax.swing.*;
import java.awt.*;
import java.awt.event.*;
import java.awt.image.BufferedImage;
import java.io.File;
import javax.imageio.ImageIO;

public class FingerprintGUI_NoOpenCV extends JFrame {

    private JTextField path1Field, path2Field;
    private JLabel img1Label, img2Label, resultLabel;
    private JProgressBar matchBar;

    public FingerprintGUI_NoOpenCV() {
        setTitle("Fingerprint Recognition System (No OpenCV)");
        setSize(600, 420);
        setDefaultCloseOperation(EXIT_ON_CLOSE);
        setLayout(new BorderLayout(8, 8));

        // Input panel
        JPanel inputPanel = new JPanel(new GridLayout(3, 1, 5, 5));
        inputPanel.setBorder(BorderFactory.createTitledBorder("Select Fingerprint Images"));

        path1Field = new JTextField("finger1.jpg");
        path2Field = new JTextField("finger2.jpg");

        inputPanel.add(makeRow("Image 1:", path1Field, "Browse 1"));
        inputPanel.add(makeRow("Image 2:", path2Field, "Browse 2"));

        JButton matchBtn = new JButton("Match Fingerprints");
        matchBtn.setBackground(new Color(33, 150, 243));
        matchBtn.setForeground(Color.WHITE);
        matchBtn.setFont(new Font("Arial", Font.BOLD, 13));
        matchBtn.addActionListener(e -> matchFingerprints());
        inputPanel.add(matchBtn);
        add(inputPanel, BorderLayout.NORTH);

        // Image preview panel
        JPanel previewPanel = new JPanel(new GridLayout(1, 2, 10, 0));
        img1Label = new JLabel("Image 1", SwingConstants.CENTER);
        img2Label = new JLabel("Image 2", SwingConstants.CENTER);
        img1Label.setBorder(BorderFactory.createTitledBorder("Fingerprint 1"));
        img2Label.setBorder(BorderFactory.createTitledBorder("Fingerprint 2"));
        previewPanel.add(img1Label);
        previewPanel.add(img2Label);
        add(previewPanel, BorderLayout.CENTER);

        // Result panel
        JPanel resultPanel = new JPanel(new GridLayout(2, 1, 3, 3));
        matchBar = new JProgressBar(0, 100);
        matchBar.setStringPainted(true);
        resultLabel = new JLabel("Click 'Match Fingerprints' to begin.", SwingConstants.CENTER);
        resultLabel.setFont(new Font("Arial", Font.BOLD, 15));
        resultPanel.add(matchBar);
        resultPanel.add(resultLabel);
        add(resultPanel, BorderLayout.SOUTH);

        setVisible(true);
    }

    private JPanel makeRow(String labelText, JTextField field, String btnText) {
        JPanel row = new JPanel(new BorderLayout(5, 0));
        row.add(new JLabel(labelText), BorderLayout.WEST);
        row.add(field, BorderLayout.CENTER);
        JButton btn = new JButton(btnText);
        btn.addActionListener(e -> {
            JFileChooser fc = new JFileChooser();
            if (fc.showOpenDialog(this) == JFileChooser.APPROVE_OPTION)
                field.setText(fc.getSelectedFile().getAbsolutePath());
        });
        row.add(btn, BorderLayout.EAST);
        return row;
    }

    private void matchFingerprints() {
        try {
            File f1 = new File(path1Field.getText().trim());
            File f2 = new File(path2Field.getText().trim());

            if (!f1.exists() || !f2.exists()) {
                resultLabel.setText("Error: File(s) not found.");
                resultLabel.setForeground(Color.RED);
                return;
            }

            BufferedImage bi1 = ImageIO.read(f1);
            BufferedImage bi2 = ImageIO.read(f2);

            // Show thumbnails
            img1Label.setIcon(new ImageIcon(bi1.getScaledInstance(150, 150, Image.SCALE_SMOOTH)));
            img2Label.setIcon(new ImageIcon(bi2.getScaledInstance(150, 150, Image.SCALE_SMOOTH)));
            img1Label.setText("");
            img2Label.setText("");

            double score = computeSimilarity(bi1, bi2);
            int pct = (int)(score * 100);
            matchBar.setValue(pct);
            matchBar.setString("Similarity: " + pct + "%");

            if (pct >= 70) {
                resultLabel.setText("Fingerprint Matched ✔  (" + pct + "% similarity)");
                resultLabel.setForeground(new Color(0, 150, 0));
            } else {
                resultLabel.setText("Fingerprint Not Matched ✖  (" + pct + "% similarity)");
                resultLabel.setForeground(Color.RED);
            }

        } catch (Exception ex) {
            resultLabel.setText("Error: " + ex.getMessage());
            resultLabel.setForeground(Color.RED);
        }
    }

    /** Computes normalized pixel similarity between two images. */
    private double computeSimilarity(BufferedImage a, BufferedImage b) {
        int w = Math.min(a.getWidth(),  b.getWidth());
        int h = Math.min(a.getHeight(), b.getHeight());
        long match = 0, total = (long) w * h;
        for (int y = 0; y < h; y++) {
            for (int x = 0; x < w; x++) {
                int pa = a.getRGB(x, y) & 0xFF;
                int pb = b.getRGB(x, y) & 0xFF;
                if (Math.abs(pa - pb) < 30) match++;
            }
        }
        return total > 0 ? (double) match / total : 0;
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(FingerprintGUI_NoOpenCV::new);
    }
}
