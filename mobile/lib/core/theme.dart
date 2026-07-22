import 'package:flutter/material.dart';

class AppTheme {
  static const Color background = Color(0xFF070B14);
  static const Color primary = Color(0xFF5B5BFF);
  static const Color secondary = Color(0xFF8B5CF6);
  static const Color accent = Color(0xFF00D4FF);
  
  static final ThemeData darkTheme = ThemeData.dark().copyWith(
    scaffoldBackgroundColor: background,
    colorScheme: const ColorScheme.dark(
      primary: primary,
      secondary: secondary,
      surface: Color(0xFF111827),
    ),
  );
}
