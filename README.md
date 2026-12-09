# Palmer Penguins ETL Pipeline
This ETL pipeline reads the Palmer Penguins dataset, cleans it, and saves the average body mass (kg) of each species in each island to a CSV file.

## Dataset
Palmer Penguins dataset, collected by Dr. Kristen Gorman and the Palmer Station LTER, and made available through the `palmerpenguins` package (Horst, Hill & Gorman, 2020). License: CC0.

- Dataset page: https://allisonhorst.github.io/palmerpenguins/
- Downloaded from (the project instructions): https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv
- `data/penguins.csv`: the full 344 row download
- `data/penguins_sample.csv`: fixed 22 row sample used for the default run and tests (includes 1 row with missing body mass and 1 duplicate row)

## Pipeline
- **Extract:** reads the CSV, using pandas dataframe, through pd.read_csv()
- **Transform:** removes duplicate data, incomplete data, then converts body mass from grams to kg, then averages mass by species and island
- **Load:** writes the summary to output/summary.csv

## Architecture
![Architecture diagram](assets/etl_architecture.png)

## What's needed to run
Docker is needed. Commands here:

```
git clone https://github.com/LeoParkk/data-project-1-lp.git
cd data-project-1-lp
docker build -t penguins-etl:1.0.0 .
docker run --rm -v "$(pwd)/output:/app/output" penguins-etl:1.0.0
```

## Output
The pipeline writes output/summary.csv on the host directory. The output folder is mounted into the container (-v "$(pwd)/output:/app/output"), so the file is still there after the container exits.

Here is what you should expect to see from the summary for sample data:
```
species,island,body_mass_kg
Adelie,Biscoe,3.69
Adelie,Dream,3.59
Adelie,Torgersen,3.56
Chinstrap,Dream,3.64
Gentoo,Biscoe,5.09
```
And for the run logs:
```
INFO:root:Rows read: 22
INFO:root:Rows rejected: 2
INFO:root:Rows written: 5
INFO:root:Elapsed time: 0.01 s
INFO:root:Output saved to output/summary.csv
```
## Tests
The command below runs all 5 tests inside the container. pytest reports pass/fail for each test. It exits with a non-zero status, if any test fails.
```
docker run --rm penguins-etl:1.0.0 pytest -v -p no:cacheprovider
```

It should say "5 passed" in the terminal. Here's what the tests do:

- `test_extract()` calls extract(), makes sure results line up with 22 rows, and 8 named columns.
- `test_transform()` makes sure conversion of body mass from g to kg, and averages by groups is correct
- `test_missing_data()` checks to see if missing body mass and duplicate rows are rejected
- `test_load()` makes sure there is a saved 1 row table, with 3 columns
- `test_full_pipeline()` runs the entire pipeline with the sample data, and makes sure the output is the same as the expected/summary_sample.csv 

 
## Extra Credit
### Run metrics
Every run logs the number of rows read, rejected and written, plus the elapsed time. This run log is in the Output section.

```
docker run --rm -v "$(pwd)/output:/app/output" ghcr.io/leoparkk/penguins-etl:1.0.0
```

### Published image (GitHub Container Registry)
The image is published at `ghcr.io/leoparkk/penguins-etl:1.0.0`. This runs the pipeline without running docker build, or cloning repo.

### Cloud execution on EC2
I launched an Ubuntu `t3.micro` EC2 instance, installed Docker with a user data script, pulled the image from GHCR, and ran the pipeline. The output was saved to a mounted `output/` folder on the instance.

Pipeline run on EC2:
![EC2 run](assets/ec2-run.png)

Saved output on EC2:
![EC2 output](assets/ec2-output.png)

Instance in the AWS Console:
![EC2 console](assets/ec2-console.png)


## Configuration
No environment variables are needed. Credentials are not needed either.


## License and credits
- Code: MIT License (see `LICENSE`).
- Data: Horst AM, Hill AP, Gorman KB (2020). palmerpenguins: Palmer Archipelago (Antarctica) penguin data. https://allisonhorst.github.io/palmerpenguins/ (CC0). Data collected by Dr. Kristen Gorman and the Palmer Station LTER.
