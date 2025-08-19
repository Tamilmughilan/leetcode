/*
Name : Tamil Mughilan E
Reg  : 3122225002145
Mini Project
🦑SQUID GAMES🦑 
*/

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>


#define RED "\033[1;31m"
#define GREEN "\033[1;32m"
#define YELLOW "\033[1;33m"
#define BLUE "\033[1;34m"
#define RESET "\033[0m"

typedef struct player {
    int id;
    char name[50];
    int Points;
    int Hp;
    int Alive;
} player;

void printAnimated(const char *text);
void removeDeadPlayers(player *Players, int *Count);
void redLightGreenLight(player *Players, int *Count);
void tugOfWar(player *Players, int *Count);
void tileGame(player *Players, int *Count);
void finalRound(player *Players, int *Count);
void saveResults(player *Players, int Count);

int main() {
    srand(time(NULL));
    int Count;

    printf(YELLOW "Enter number of players: " RESET);
    scanf("%d", &Count);

    player *Players = (player *)malloc(Count * sizeof(player));

    for (int i = 0; i < Count; i++) {
        Players[i].id = i + 1;
        sprintf(Players[i].name, "Player%d", i + 1);
        Players[i].Points = 0;
        Players[i].Hp = 100;
        Players[i].Alive = 1;
    }

    printAnimated(GREEN "Welcome to ƪ(˘⌣˘)ʃ SQUID GAMES ƪ(˘⌣˘)ʃ\n");

    redLightGreenLight(Players, &Count);
    tugOfWar(Players, &Count);
    tileGame(Players, &Count);
    finalRound(Players, &Count);
    saveResults(Players, Count);

    free(Players);
    return 0;
}

void printAnimated(const char *text) {
    while (*text) {
        printf("%c", *text++);
        fflush(stdout);
        usleep(50000);
    }
    printf("\n");
}

void removeDeadPlayers(player *Players, int *Count) {
    int newCount = 0;
    player *survivors = (player *)malloc(*Count * sizeof(player));

    for (int i = 0; i < *Count; i++) {
        if (Players[i].Alive) {
            survivors[newCount++] = Players[i];
        }
    }

    for (int i = 0; i < newCount; i++) {
        Players[i] = survivors[i];
    }

    *Count = newCount;
    free(survivors);
}

void redLightGreenLight(player *Players, int *Count) {
    printAnimated(RED "\nƪ(˘⌣˘)ʃ  Mugunghwa-kkochi Pieossseubnida?  ƪ(˘⌣˘)ʃ\n");

    for (int i = 0; i < *Count; i++) {
        if (Players[i].Alive) {
            if (rand() % 2) {
                Players[i].Points += 10;
                printf(GREEN "%s Congratulations.. You made it to the next round  >.<\n\n" RESET, Players[i].name);
            } else {
                Players[i].Alive = 0;
                printf(RED "%s Poor Guy :(\n" RESET, Players[i].name);
            }
        }
    }

    removeDeadPlayers(Players, Count);
    printf(YELLOW "%d Players. Congratulations..You are moving to the next round ^_~\n" RESET, *Count);
}

void tugOfWar(player *Players, int *Count) {
    printAnimated(BLUE "\nPull it as hard as you can ○( ＾皿＾)っ Hehehe…\n");

    for (int i = 0; i < *Count; i += 2) {
        if (i + 1 >= *Count) break;

        int strength1 = rand() % 100;
        int strength2 = rand() % 100;

        printf("%s VS %s\n", Players[i].name, Players[i + 1].name);

        if (strength1 > strength2) {
            Players[i].Points += 20;
            Players[i + 1].Alive = 0;
            printf(GREEN "%s wins! %s eliminated!\n" RESET, Players[i].name, Players[i + 1].name);
        } else {
            Players[i + 1].Points += 20;
            Players[i].Alive = 0;
            printf(GREEN "%s wins! %s eliminated!\n" RESET, Players[i + 1].name, Players[i].name);
        }
    }

    removeDeadPlayers(Players, Count);
    printf(YELLOW "%d Players. Congratulations..You are moving to the next round ^_~\n" RESET, *Count);
}

void tileGame(player *Players, int *Count) {
    printAnimated(YELLOW "\nTile Game - You have a 50/50 chance ƪ(˘⌣˘)ʃ\n");

    for (int i = 0; i < *Count; i++) {
        if (Players[i].Alive) {
            char choice;
            printf("%s, choose Left L or Right R: ", Players[i].name);
            scanf(" %c", &choice);

            if (rand() % 2) {
                Players[i].Points += 30;
                printf(GREEN "%s Congratulations.. You made it to the next round  >.<\n" RESET, Players[i].name);
            } else {
                Players[i].Alive = 0;
                printf(RED "%s Poor Guy fell :(\n"RESET, Players[i].name);
            }
        }
    }

    removeDeadPlayers(Players, Count);
    printf(YELLOW "%d players survived!\n" RESET, *Count);
}

void finalRound(player *Players, int *Count) {
    printAnimated(RED "\nFinale - The Squid Game ƪ(˘⌣˘)ʃ\n");

    while (*Count > 1) {
        int originalCount = *Count;

        if (originalCount % 2 != 0) {
            int luckyIndex = rand() % originalCount;
            printf("%s gets a bye in this round.\n", Players[luckyIndex].name);
            
            player temp = Players[luckyIndex];
            for (int j = luckyIndex; j < originalCount - 1; j++) {
                Players[j] = Players[j + 1];
            }
            Players[originalCount - 1] = temp;
            originalCount--;
        }

        for (int i = 0; i < originalCount; i += 2) {
            if (i + 1 >= originalCount) break;

            printf("\nBattle: %s vs %s\n", Players[i].name, Players[i + 1].name);

            Players[i].Hp = 100;
            Players[i + 1].Hp = 100;

            while (Players[i].Hp > 0 && Players[i + 1].Hp > 0) {
                char action1, action2;
                printf("%s: Attack A or Defend D? ", Players[i].name);
                scanf(" %c", &action1);

                printf("%s: Attack A or Defend D? ", Players[i + 1].name);
                scanf(" %c", &action2);

                int attack1 = (rand() % 21 + 10);
                int attack2 = (rand() % 21 + 10);

                if (action1 == 'D' || action1 == 'd') attack1 /= 2;
                if (action2 == 'D' || action2 == 'd') attack2 /= 2;

                Players[i + 1].Hp -= attack1;
                Players[i].Hp -= attack2;

                printf("%s HP: %d, %s HP: %d\n", Players[i].name, Players[i].Hp, Players[i + 1].name, Players[i + 1].Hp);
            }

            if (Players[i].Hp <= 0) Players[i].Alive = 0;
            if (Players[i + 1].Hp <= 0) Players[i + 1].Alive = 0;
        }

        removeDeadPlayers(Players, Count);
    }

    if (*Count == 1) {
        printf(GREEN " WINNER: %s! \n" RESET, Players[0].name);
        Players[0].Points += 50;
    }
}

void saveResults(player *Players, int Count) {
    FILE *file = fopen("game_results.txt", "w");
    if (!file) {
        printf(RED "Error saving results.\n" RESET);
        return;
    }

    fprintf(file, "WINNER: %s - Points: %d\n", Players[0].name, Players[0].Points);
    fclose(file);
}
