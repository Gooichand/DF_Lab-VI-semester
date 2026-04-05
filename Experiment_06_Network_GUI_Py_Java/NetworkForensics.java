import javax.swing.*;
import java.awt.*;
import java.awt.event.*;
import java.io.*;
import java.util.*;

public class NetworkForensics extends JFrame {

    private JTextArea logArea;
    private JTextArea resultArea;
    private JLabel statusLabel;

    public NetworkForensics() {
        setTitle("Network Forensics Monitor — Java GUI");
        setSize(700, 560);
        setDefaultCloseOperation(EXIT_ON_CLOSE);
        setLayout(new BorderLayout(5, 5));

        // Button panel
        JPanel btnPanel = new JPanel(new FlowLayout(FlowLayout.LEFT));
        JButton openBtn   = new JButton("Open Log File");
        JButton sampleBtn = new JButton("Load Sample Log");
        JButton analyzeBtn = new JButton("Analyze Logs");
        analyzeBtn.setBackground(new Color(33, 150, 243));
        analyzeBtn.setForeground(Color.WHITE);
        btnPanel.add(openBtn);
        btnPanel.add(sampleBtn);
        btnPanel.add(analyzeBtn);
        add(btnPanel, BorderLayout.NORTH);

        // Center split pane
        JSplitPane split = new JSplitPane(JSplitPane.VERTICAL_SPLIT);
        split.setDividerLocation(200);

        logArea = new JTextArea();
        logArea.setFont(new Font("Courier New", Font.PLAIN, 12));
        split.setTopComponent(new JScrollPane(logArea));

        resultArea = new JTextArea();
        resultArea.setFont(new Font("Courier New", Font.PLAIN, 12));
        resultArea.setBackground(new Color(30, 30, 30));
        resultArea.setForeground(new Color(0, 255, 0));
        resultArea.setEditable(false);
        split.setBottomComponent(new JScrollPane(resultArea));

        add(split, BorderLayout.CENTER);

        statusLabel = new JLabel("Ready. Open a log file or load sample.");
        statusLabel.setBorder(BorderFactory.createLoweredBevelBorder());
        add(statusLabel, BorderLayout.SOUTH);

        // Listeners
        openBtn.addActionListener(e -> openFile());
        sampleBtn.addActionListener(e -> loadSample());
        analyzeBtn.addActionListener(e -> analyzeLogs());

        setVisible(true);
    }

    private void openFile() {
        JFileChooser fc = new JFileChooser();
        if (fc.showOpenDialog(this) == JFileChooser.APPROVE_OPTION) {
            readFile(fc.getSelectedFile());
        }
    }

    private void loadSample() {
        readFile(new File("sample_log.txt"));
    }

    private void readFile(File file) {
        try (BufferedReader br = new BufferedReader(new FileReader(file))) {
            logArea.setText("");
            String line;
            while ((line = br.readLine()) != null)
                logArea.append(line + "\n");
            statusLabel.setText("Loaded: " + file.getName());
        } catch (Exception ex) {
            statusLabel.setText("Error: " + ex.getMessage());
        }
    }

    private void analyzeLogs() {
        String[] lines = logArea.getText().split("\n");
        int failed = 0, errors = 0, suspicious = 0;
        Map<String, Integer> ipCount = new LinkedHashMap<>();

        for (String line : lines) {
            if (line.trim().isEmpty()) continue;
            String lower = line.toLowerCase();
            String[] parts = line.split(" ");
            if (parts.length > 0) {
                String ip = parts[0];
                if (ip.matches("\\d+\\.\\d+\\.\\d+\\.\\d+"))
                    ipCount.merge(ip, 1, Integer::sum);
            }
            if (lower.contains("failed"))      { failed++;    suspicious++; }
            if (lower.contains("error") ||
                lower.contains("unauthorized") ||
                lower.contains("scan"))        { errors++;    suspicious++; }
        }

        StringBuilder sb = new StringBuilder();
        sb.append("=============================================\n");
        sb.append("  FORENSIC ANALYSIS REPORT\n");
        sb.append("=============================================\n");
        sb.append(String.format("  Total Log Entries   : %d%n", lines.length));
        sb.append(String.format("  Failed Logins       : %d%n", failed));
        sb.append(String.format("  Error/Alert Entries : %d%n", errors));
        sb.append(String.format("  Suspicious Total    : %d%n%n", suspicious));
        sb.append("  Repeated IPs (possible attackers):\n");

        boolean found = false;
        for (Map.Entry<String, Integer> e : ipCount.entrySet()) {
            if (e.getValue() > 2) {
                sb.append(String.format("    %s  ->  %d attempts  [SUSPICIOUS]%n",
                        e.getKey(), e.getValue()));
                found = true;
            }
        }
        if (!found) sb.append("    None detected.\n");
        sb.append("=============================================");

        resultArea.setText(sb.toString());
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(NetworkForensics::new);
    }
}
