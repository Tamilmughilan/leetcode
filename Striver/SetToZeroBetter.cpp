#include <iostream>
using namespace std;

//zeroMatrix function
vector<vector<int>> zeroMatrix(vector<vector<int>> &matrix, int n, int m){

    int row[n] = {0};
    int col[m] = {0};

    for (int i = 0; i < n; i++){
        for (int j = 0; j < m; j++){
            if (matrix[i][j] == 0){
                row[i] = 1;

                col[j] = 1;
            }
        }
    }

    for (int i = 0; i < n; i++){
        for (int j = 0; j < m; j++){
            if (row[i] || col[j]){
                matrix[i][j] = 0;
            }
        }
    }
    return matrix;
}

//main

int main(){

    vector<vector<int>> matrix = {{1,1,1}, {1,0,1}, {1,1,0}};
    int n = matrix.size();
    int m = matrix[0].size();

    vector<vector<int>> ans = zeroMatrix(matrix, n, m);

    cout << "Final";

    for (auto it : ans){
        for (auto ele : it){
            cout << ele << " ";
        }
        cout << "n";
    }
    return 0;
}