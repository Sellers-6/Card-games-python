# nolint start

{
  library(ggplot2)
  library(dplyr)
  library(tidyr)
  library(stringr)
  library(purrr)
}

# Data read and clean

data <- read.csv("barbuGameData.csv")

data

parse_list_column <- function(col) {
  col %>%
    str_remove_all("\\[|\\]|'") %>%   # remove brackets AND single quotes
    str_split(",\\s*") %>%            # split into values
    map(as.numeric)                    # convert to numeric vectors
}

data <- data %>%
  mutate(
    Player1Score = parse_list_column(Player1Score),
    Player2Score = parse_list_column(Player2Score),
    Player3Score = parse_list_column(Player3Score),
    Player4Score = parse_list_column(Player4Score),
    
    Player1RoundScores = parse_list_column(Player1RoundScores),
    Player2RoundScores = parse_list_column(Player2RoundScores),
    Player3RoundScores = parse_list_column(Player3RoundScores),
    Player4RoundScores = parse_list_column(Player4RoundScores),
    
    Player1Doubles = parse_list_column(Player1Doubles),
    Player2Doubles = parse_list_column(Player2Doubles),
    Player3Doubles = parse_list_column(Player3Doubles),
    Player4Doubles = parse_list_column(Player4Doubles)
  )

data

players <- c("George", "Ria", "Da", "Ma")

player1 <- players[1]
player2 <- players[2]
player3 <- players[3]
player4 <- players[4]

tidy_data <- data %>%
  pivot_longer(
    cols = matches("Player[1-4](Score|RoundScores|Doubles)"),
    names_to = c("PlayerID", "variable"),
    names_pattern = "Player(\\d)(.*)"
  ) %>%
  pivot_wider(
    names_from = variable,
    values_from = value
  )

colnames(tidy_data)[colnames(tidy_data) == ""] <- "Player"

player1_data <- tidy_data %>%
  filter(PlayerID == player1)

player1_data

player1_data$Score[1]

totalRounds <- 24



p1scoreDF <- data.frame(Round = 1:totalRounds, Score = player1_data$Score[1])

ggplot(p1scoreDF, aes(x = Round, y = Score)) +
  geom_line() +
  geom_point() +
  labs(title = paste("Score Progression for", player1),
       x = "Round",
       y = "Score") +
  theme_minimal()

data$Player1Score[1]

gamesPlayed <- nrow(data)
gamesPlayed



# nolint end