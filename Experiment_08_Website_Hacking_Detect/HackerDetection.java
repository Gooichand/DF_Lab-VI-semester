import java.io.*;
import java.util.*;

public class HackerDetection {

    static final String LOGFILE   = "serverlog.txt";
    static final int    THRESHOLD = 3;

    public static void main(String[] args) throws Exception {
        System.out.println("==================================================");
        System.out.println("  Website Hacking Detection — Java");
        System.out.println("==================================================");

        Map<String, Integer> failed  = new LinkedHashMap<>();
        Map<String, Integer> success = new LinkedHashMap<>();
        int total = 0;

        try (BufferedReader br = new BufferedReader(new FileReader(LOGFILE))) {
            String line;
            while ((line = br.readLine()) != null) {
                line = line.trim();
                if (line.isEmpty()) continue;
                String[] parts = line.split("\\s+");
                if (parts.length < 3) continue;
                String ip     = parts[0];
                String action = parts[2];
                if (action.equals("failed"))
                    failed.merge(ip, 1, Integer::sum);
                else if (action.equals("success"))
                    success.merge(ip, 1, Integer::sum);
                total++;
            }
        } catch (FileNotFoundException e) {
            System.out.println("Error: '" + LOGFILE + "' not found.");
            return;
        }

        System.out.printf("%n  Log entries analyzed: %d%n%n", total);
        System.out.printf("  %-20s %-10s %-10s %s%n", "IP Address", "Failed", "Success", "Verdict");
        System.out.println("  " + "-".repeat(55));

        Set<String> allIPs = new TreeSet<>();
        allIPs.addAll(failed.keySet());
        allIPs.addAll(success.keySet());

        List<String> hackers = new ArrayList<>();
        for (String ip : allIPs) {
            int f = failed.getOrDefault(ip, 0);
            int s = success.getOrDefault(ip, 0);
            String verdict = f > THRESHOLD ? "-> Possible Hacker Machine" : "Normal";
            if (f > THRESHOLD) hackers.add(ip);
            System.out.printf("  %-20s %-10d %-10d %s%n", ip, f, s, verdict);
        }

        System.out.println("\n==================================================");
        if (!hackers.isEmpty()) {
            System.out.println("  Suspicious IP Addresses Detected:");
            for (String ip : hackers)
                System.out.println("    " + ip + "  -> Possible Hacker Machine");
        } else {
            System.out.println("  No suspicious activity detected.");
        }
        System.out.println("==================================================");
        System.out.println("\nAnalysis Completed Successfully.");
    }
}
