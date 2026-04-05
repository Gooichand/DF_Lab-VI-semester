// FingerprintGUI.java — Requires OpenCV Java library
// If OpenCV is NOT installed, use FingerprintGUI_NoOpenCV.java instead.

import org.opencv.core.*;
import org.opencv.features2d.*;
import org.opencv.imgcodecs.Imgcodecs;

import javax.swing.*;
import java.awt.*;
import java.awt.event.*;
import java.io.File;

public class FingerprintGUI extends JFrame {

    static { System.loadLibrary(Core.NATIVE_LIBRARY_NAME); }

    private JLabel img1Label, img2Label, resultLabel;
    private JTextField path1Field, path2Field;

    public FingerprintGUI() {
        setTitle("Fingerprint Recognition System");
        setSize(520, 380);
        setDefaultCloseOperation(EXIT_ON_CLOSE);
        setLayout(new BorderLayout(8, 8));

        JPanel inputPanel = new JPanel(new GridLayout(3, 1, 5, 5));
        inputPanel.setBorder(BorderFactory.createTitledBorder("Fingerprint Images"));

        path1Field = new JTextField("finger1.jpg");
        path2Field = new JTextField("finger2.jpg");
        JButton browseBtn1 = new JButton("Browse 1");
        JButton browseBtn2 = new JButton("Browse 2");

        JPanel row1 = new JPanel(new BorderLayout());
        row1.add(new JLabel("Image 1: "), BorderLayout.WEST);
        row1.add(path1Field, BorderLayout.CENTER);
        row1.add(browseBtn1, BorderLayout.EAST);

        JPanel row2 = new JPanel(new BorderLayout());
        row2.add(new JLabel("Image 2: "), BorderLayout.WEST);
        row2.add(path2Field, BorderLayout.CENTER);
        row2.add(browseBtn2, BorderLayout.EAST);

        JButton matchBtn = new JButton("Match Fingerprints");
        matchBtn.setBackground(new Color(33, 150, 243));
        matchBtn.setForeground(Color.WHITE);
        matchBtn.setFont(new Font("Arial", Font.BOLD, 14));

        inputPanel.add(row1);
        inputPanel.add(row2);
        inputPanel.add(matchBtn);
        add(inputPanel, BorderLayout.NORTH);

        resultLabel = new JLabel("Result will appear here.", SwingConstants.CENTER);
        resultLabel.setFont(new Font("Arial", Font.BOLD, 16));
        resultLabel.setBorder(BorderFactory.createEtchedBorder());
        add(resultLabel, BorderLayout.CENTER);

        JLabel infoLabel = new JLabel(
            "Dataset: SOCOFing — https://www.kaggle.com/datasets/ruizgara/socofing",
            SwingConstants.CENTER);
        infoLabel.setFont(new Font("Arial", Font.ITALIC, 11));
        add(infoLabel, BorderLayout.SOUTH);

        browseBtn1.addActionListener(e -> {
            JFileChooser fc = new JFileChooser();
            if (fc.showOpenDialog(this) == JFileChooser.APPROVE_OPTION)
                path1Field.setText(fc.getSelectedFile().getAbsolutePath());
        });
        browseBtn2.addActionListener(e -> {
            JFileChooser fc = new JFileChooser();
            if (fc.showOpenDialog(this) == JFileChooser.APPROVE_OPTION)
                path2Field.setText(fc.getSelectedFile().getAbsolutePath());
        });

        matchBtn.addActionListener(e -> matchFingerprints());

        setVisible(true);
    }

    private void matchFingerprints() {
        String p1 = path1Field.getText().trim();
        String p2 = path2Field.getText().trim();

        if (!new File(p1).exists() || !new File(p2).exists()) {
            resultLabel.setText("Error: Image file(s) not found.");
            resultLabel.setForeground(Color.RED);
            return;
        }

        Mat img1 = Imgcodecs.imread(p1, Imgcodecs.IMREAD_GRAYSCALE);
        Mat img2 = Imgcodecs.imread(p2, Imgcodecs.IMREAD_GRAYSCALE);

        ORB orb = ORB.create();
        MatOfKeyPoint kp1 = new MatOfKeyPoint(), kp2 = new MatOfKeyPoint();
        Mat des1 = new Mat(), des2 = new Mat();

        orb.detectAndCompute(img1, new Mat(), kp1, des1);
        orb.detectAndCompute(img2, new Mat(), kp2, des2);

        BFMatcher matcher = BFMatcher.create(Core.NORM_HAMMING, true);
        MatOfDMatch matches = new MatOfDMatch();
        matcher.match(des1, des2, matches);

        int count = matches.toArray().length;
        System.out.println("Total Matches: " + count);

        if (count > 30) {
            resultLabel.setText("Fingerprint Matched ✔  (Matches: " + count + ")");
            resultLabel.setForeground(new Color(0, 150, 0));
        } else {
            resultLabel.setText("Fingerprint Not Matched ✖  (Matches: " + count + ")");
            resultLabel.setForeground(Color.RED);
        }
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(FingerprintGUI::new);
    }
}
