let name = "vaishnav";
function greet(){
    console.log ("hey" + name); 
}

greet();



function outerFunction(){
    let message ="hey vaishnav";

    function innerFunction(){
        console.log(message);
    }
    return innerFunction;
}

const result= outerFunction();
result();

//Create a counter using closures.

function counter(){
    let count= 0;
    return function(){
        count ++;
        console.log(count);
    };
}

const vaish=counter();
vaish();
vaish();
vaish();
vaish();

//must have to do

function bankAccount() {

    let balance = 1000;

    return {

        deposit: function(amount) {

            balance = balance + amount;

            console.log("Balance:", balance);

        },

        withdraw: function(amount) {

            if (amount <= balance) {

                balance = balance - amount;

                console.log("Balance:", balance);

            } else {

                console.log("Insufficient balance");

            }

        },

        checkBalance: function() {

            console.log("Balance:", balance);

        }

    };

}

const account = bankAccount();

account.deposit(500);

account.withdraw(200);

account.checkBalance();

