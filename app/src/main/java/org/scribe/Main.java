package org.scribe;

import javax.swing.*;

public class Main {
    public static void main(String[] args) {
        try {
            UIManager.setLookAndFeel(UIManager.getSystemLookAndFeelClassName());
        } catch (Exception e) {
            e.printStackTrace();
        }

        JLabel label = new JLabel();
        label.setText("The quick brown fox jumps over the lazy dog");

        JFrame frame = new JFrame("Hello Window");
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setSize(640, 360);
        frame.setVisible(true);
        frame.add(label);
    }
}
